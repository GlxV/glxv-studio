"""Small painter's journal. One ordered list drives SVG, still and timelapse."""
from dataclasses import dataclass, field
import subprocess
from xml.etree import ElementTree as ET

import numpy as np
from PySide6.QtCore import Qt, QRectF
from PySide6.QtGui import QColor, QImage, QLinearGradient, QPainter, QPainterPath, QPen


def oval(x,y,rx,ry=None):
    p = QPainterPath()
    if ry is None:
        ry = rx
    p.addEllipse(QRectF(x-rx,y-ry,rx*2,ry*2))
    return p


def curve(start,*sections):
    """Sections are XY endpoints, quadratic controls + endpoint, or cubic controls + endpoint."""
    p = QPainterPath()
    p.moveTo(*start)
    for seg in sections:
        if seg is None:
            p.closeSubpath()
        else:
            {2:p.lineTo,4:p.quadTo,6:p.cubicTo}[len(seg)](*seg)
    return p


def svgpath(p):
    data = []
    for i in range(p.elementCount()):
        e = p.elementAt(i)
        cmd = {0:"M",1:"L",2:"C",3:""}[e.type.value]
        data.append(f"{cmd}{e.x:.3f} {e.y:.3f}")
    return " ".join(data)


@dataclass
class Mark:
    path: QPainterPath
    fill: object = None
    stroke: str = None
    width: float = 1.
    alpha: float = 1.
    clip: QPainterPath = None
    cost: float = 1.

    def paint(self, painter, fraction=1.):
        painter.save()
        painter.setOpacity(self.alpha)
        if self.clip is not None:
            painter.setClipPath(self.clip)
        if isinstance(self.fill,tuple):
            x,y,u,v,*colors = self.fill
            gradient = QLinearGradient(x,y,u,v)
            for i,c in enumerate(colors):
                gradient.setColorAt(i/(len(colors)-1),QColor(c))
            painter.setBrush(gradient)
        elif self.fill:
            painter.setBrush(QColor(self.fill))
        else:
            painter.setBrush(Qt.NoBrush)
        if self.stroke:
            pen = QPen(QColor(self.stroke),self.width,Qt.SolidLine,Qt.RoundCap,Qt.RoundJoin)
            painter.setPen(pen)
        else:
            painter.setPen(Qt.NoPen)
        if fraction<1 and not self.fill:
            painter.drawPath(self.path.trimmed(0.,fraction))
        elif fraction>=1:
            painter.drawPath(self.path)
        painter.restore()


@dataclass
class Layer:
    name: str
    duration: float
    draft: bool = False
    trace: bool = False
    marks: list = field(default_factory=list)


class Book:
    def __init__(self,w,h,ground):
        self.w,self.h,self.ground = w,h,ground
        self.layers = []

    def layer(self,name,duration,draft=False,trace=False):
        self.layers.append(Layer(name,duration,draft,trace))

    def add(self,*args,**kwargs):
        self.layers[-1].marks.append(Mark(*args,**kwargs))

    def svg(self,path):
        root = ET.Element("svg",xmlns="http://www.w3.org/2000/svg",width=str(self.w),
            height=str(self.h),viewBox=f"0 0 {self.w} {self.h}")
        defs = ET.SubElement(root,"defs")
        ET.SubElement(root,"rect",width="100%",height="100%",fill=self.ground)
        gradients,clips = {},{}
        for layer in self.layers:
            g = ET.SubElement(root,"g",id=layer.name)
            if layer.draft:
                g.set("display","none")
            for m in layer.marks:
                fill = m.fill or "none"
                if isinstance(fill,tuple):
                    if fill not in gradients:
                        tag = "g"+str(len(gradients))
                        gradients[fill] = tag
                        x,y,u,v,*colors = fill
                        grad = ET.SubElement(defs,"linearGradient",id=tag,gradientUnits="userSpaceOnUse",
                            x1=str(x),y1=str(y),x2=str(u),y2=str(v))
                        for j,c in enumerate(colors):
                            ET.SubElement(grad,"stop",{"offset":str(j/(len(colors)-1)),"stop-color":c})
                    fill = f"url(#{gradients[fill]})"
                d = {"d":svgpath(m.path),"fill":fill,"fill-rule":"evenodd",
                     "stroke":m.stroke or "none","stroke-width":str(m.width),
                     "stroke-linecap":"round","stroke-linejoin":"round","opacity":str(m.alpha)}
                if m.clip is not None:
                    key = id(m.clip)
                    if key not in clips:
                        tag = "clip"+str(len(clips))
                        clips[key] = tag
                        ET.SubElement(ET.SubElement(defs,"clipPath",id=tag),"path",d=svgpath(m.clip))
                    d["clip-path"] = "url(#"+clips[key]+")"
                ET.SubElement(g,"path",d)
        ET.indent(root)
        ET.ElementTree(root).write(path,encoding="utf-8",xml_declaration=True)

    def canvas(self,width):
        height = round(width*self.h/self.w)
        image = QImage(width,height,QImage.Format_RGB32)
        image.fill(QColor(self.ground))
        return image

    def pen(self,img):
        p = QPainter(img)
        p.setRenderHint(QPainter.Antialiasing)
        p.scale(img.width()/self.w,img.height()/self.h)
        return p

    def still(self,width):
        img = self.canvas(width)
        with self.pen(img) as painter:
            for layer in self.layers:
                if not layer.draft:
                    for mark in layer.marks:
                        mark.paint(painter)
        return img

    def frames(self,width,fps):
        image = self.canvas(width)
        checkpoint = None
        for layer in self.layers:
            if layer.draft and checkpoint is None:
                checkpoint = image.copy()
            if checkpoint is not None and not (layer.draft or layer.trace):
                # Lift construction lines only, preserving earlier paint.
                for k in range(1,round(fps*.375)+1):
                    frame = image.copy()
                    with QPainter(frame) as p:
                        p.setOpacity(k/round(fps*.375))
                        p.drawImage(0,0,checkpoint)
                    yield frame
                image,checkpoint = checkpoint,None
            marks = layer.marks
            total = sum(m.cost for m in marks)
            count = max(1,round(fps*layer.duration))
            done,i = 0.,0
            print(layer.name,len(marks),count,flush=True)
            for k in range(1,count+1):
                limit = total*k/count
                with self.pen(image) as painter:
                    while i<len(marks) and done+marks[i].cost<=limit+1e-7:
                        marks[i].paint(painter)
                        done += marks[i].cost
                        i += 1
                if i<len(marks) and not marks[i].fill:
                    frame = image.copy()
                    with self.pen(frame) as painter:
                        marks[i].paint(painter,(limit-done)/marks[i].cost)
                    yield frame
                else:
                    yield QImage(image)
            assert i==len(marks)
            if layer.trace and checkpoint is not None:
                with self.pen(checkpoint) as ink:
                    for mark in marks:
                        mark.paint(ink)
        for _ in range(round(1.75*fps)):
            yield QImage(image)

    def movie(self,path,width,fps,binary):
        h = round(width*self.h/self.w)
        if width%2 or h%2 or fps<4:
            raise ValueError("H.264 yuv420p needs even width and height. Use at least 4 fps.")
        args = [str(binary),"-hide_banner","-loglevel","error","-n","-f","rawvideo",
            "-pix_fmt","bgra","-s",f"{width}x{h}","-framerate",str(fps),"-i","pipe:0",
            "-an","-vf","scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
            "-c:v","libx264","-crf","15","-preset","medium","-threads","6","-colorspace","bt709",
            "-color_primaries","bt709","-color_trc","bt709","-movflags","+faststart",str(path)]
        with subprocess.Popen(args,stdin=subprocess.PIPE) as proc:
            for n,frame in enumerate(self.frames(width,fps),1):
                proc.stdin.write(frame.constBits())
            proc.stdin.close()
            if proc.wait():
                raise RuntimeError("FFmpeg failed. Check output path, codec support and available space.")
        if frame != self.still(width):
            raise ValueError("The last drawing differs from an independent full replay")
        return n


def paper(image,seed):
    """Fixed paper grain for the print. Keep the vector master editable."""
    raw = np.frombuffer(image.bits(),dtype=np.uint8).reshape(image.height(),image.width(),4)
    noise = np.random.default_rng(seed).normal(0,3.3,raw.shape[:2]).astype(np.int16)
    for c in range(3):
        raw[:,:,c] = np.clip(raw[:,:,c]+noise,0,255)
    return image
