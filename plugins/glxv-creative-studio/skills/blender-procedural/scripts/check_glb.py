"""Reimport a local, self-contained binary glTF in a fresh Blender process."""
import argparse
import json
import math
from pathlib import Path
import struct
import sys

import bpy
from mathutils import Vector

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def read_glb(path):
    with path.open("rb") as f:
        magic, version, size, json_size, kind = struct.unpack("<4sIII4s", f.read(20))
        if (magic, version, size, kind) != (b"glTF", 2, path.stat().st_size, b"JSON"):
            raise ValueError("Invalid GLB 2.0 header or length")
        if not 0 < json_size <= min(size-20, 64*1024*1024):
            raise ValueError("Invalid or oversized JSON section")
        doc = json.loads(f.read(json_size).decode("utf-8"))
        if any("uri" in item for key in ("buffers","images") for item in doc.get(key,[])):
            raise ValueError("This check only accepts resources embedded in bufferViews")
        binary_size, kind = struct.unpack("<I4s",f.read(8))
        if kind != b"BIN\x00" or f.tell()+binary_size != size:
            raise ValueError("Missing or incomplete BIN section")
        if len(doc["buffers"]) != 1 or not 0 <= binary_size-doc["buffers"][0]["byteLength"] <= 3:
            raise ValueError("Buffer size mismatch")
        for view in doc["bufferViews"]:
            if view.get("byteOffset",0)+view["byteLength"] > binary_size:
                raise ValueError("bufferView outside BIN section")
        return doc


def check():
    p = argparse.ArgumentParser(description=("Reimporte um glTF binário local e autocontido em outro processo do Blender." if _PT else __doc__))
    p.add_argument("model", type=Path)
    p.add_argument("--min-meshes",type=int,default=1)
    p.add_argument("--min-materials",type=int,default=0)
    a = p.parse_args(sys.argv[sys.argv.index("--")+1:])
    if not bpy.app.background or bpy.data.filepath:
        raise RuntimeError("Use an empty Blender background process")
    path = a.model.resolve(strict=True)
    doc = read_glb(path)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    if bpy.ops.import_scene.gltf(filepath=str(path)) != {"FINISHED"}:
        raise ValueError("Import failed")
    objs = [o for o in bpy.context.scene.objects if o.type=="MESH"]
    mats = {m.name for o in objs for m in o.data.materials if m}
    if len(objs)<a.min_meshes or len(mats)<a.min_materials:
        raise ValueError(f"Only {len(objs)} mesh objects and {len(mats)} materials")
    triangles = 0
    corners = []
    for ob in objs:
        mesh = ob.data
        if not mesh.polygons or any(not all(map(math.isfinite, v.co)) for v in mesh.vertices):
            raise ValueError(f"Empty or invalid mesh in {ob.name}")
        mesh.calc_loop_triangles()
        triangles += len(mesh.loop_triangles)
        corners.extend(ob.matrix_world @ Vector(c) for c in ob.bound_box)
    spans = [round(max(ax)-min(ax),5) for ax in zip(*corners)]
    if not triangles or not all(map(math.isfinite,spans)) or max(spans)<=0:
        raise ValueError("Degenerate scene")
    print("GLB_OK",json.dumps(dict(mesh_objects=len(objs),materials=len(mats),triangles=triangles,
        dimensions=spans,extensions=doc.get("extensionsUsed",[]),animations=len(doc.get("animations",[])))))


if __name__ == "__main__":
    check()
