"""Check the encoded Duas-correntes movie against a new vector replay."""
from pathlib import Path
import argparse
import json
import math
import shutil
import subprocess

import numpy as np

from koi import draw

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def check(movie, seed, ffmpeg, ffprobe, tolerance):
    data = json.loads(subprocess.check_output([
        ffprobe, "-v", "error", "-show_streams", "-of", "json", str(movie)]))
    if len(data["streams"]) != 1:
        raise ValueError("Expected a silent drawing with exactly one stream")
    s = data["streams"][0]
    if (s["codec_name"], s["pix_fmt"], s.get("color_space")) != ("h264","yuv420p","bt709"):
        raise ValueError("Unexpected format or color matrix")
    w,h = s["width"],s["height"]
    num,den = map(int,s["avg_frame_rate"].split("/"))
    if not (160 <= w <= 3840 and h*4 == w*5 and den == 1 and 4<=num<=120):
        raise ValueError("Expected a 4:5 picture with integer FPS")
    probe = [ffprobe, "-v", "error", "-select_streams", "v:0", "-show_entries",
             "frame=best_effort_timestamp_time", "-of", "json", str(movie)]
    frames = json.loads(subprocess.check_output(probe))["frames"]
    times = [float(f.get("best_effort_timestamp_time", "nan")) for f in frames]
    tick, scale = map(int, s["time_base"].split("/"))
    regular = len(times) > 1 and all(b > a and abs(b-a-1/num) <= tick/scale + 1e-6
                                     for a,b in zip(times,times[1:]))
    print("cadence=" + ("regular" if regular else "irregular_or_missing"))
    args = [ffmpeg,"-v","error","-xerror","-i",str(movie),"-an","-vf",
            "scale=in_color_matrix=bt709:in_range=tv:out_range=full,format=bgra",
            "-fps_mode","passthrough","-f","rawvideo","pipe:1"]
    nbytes = w*h*4
    worst = (0.,0)
    count = 0
    with subprocess.Popen(args,stdout=subprocess.PIPE) as proc:
        try:
            for i,img in enumerate(draw(seed).frames(w,num)):
                raw = proc.stdout.read(nbytes)
                if len(raw)!=nbytes:
                    raise ValueError(f"Short video at frame {i}")
                # Lattice shifted on every frame to cover thin linework at bounded cost.
                def sample(raw_pixels):
                    pixels = np.frombuffer(raw_pixels,dtype=np.uint8).reshape(h,w,4)
                    return pixels[(i//5)%5::5,i%5::5,:3].astype(np.int16)
                error = np.abs(sample(img.constBits())-sample(raw)).mean()
                worst = max(worst,(float(error),i))
                count += 1
            if proc.stdout.read(1):
                raise ValueError("Unexpected extra frames")
            if proc.wait():
                raise RuntimeError("FFmpeg failed")
        finally:
            proc.stdout.close()
            if proc.poll() is None:
                proc.terminate()
    print(f"frames={count} worst_sampled_MAE={worst[0]:.4f}/255 frame={worst[1]}")
    if worst[0]>tolerance:
        raise ValueError("Visual mismatch. Check seed, frame order and color conversion.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=("Compare o vídeo Duas Correntes com uma nova reprodução vetorial." if _PT else __doc__))
    parser.add_argument("movie",type=Path)
    parser.add_argument("--seed",type=int,default=334)
    parser.add_argument("--ffmpeg",default="ffmpeg")
    parser.add_argument("--ffprobe",default="ffprobe")
    parser.add_argument("--tolerance",type=float,default=5.,
                        help=("Erro médio absoluto por canal permitido em cada quadro amostrado" if _PT else "Allowed mean absolute channel error on any sampled frame"))
    a = parser.parse_args()
    if not math.isfinite(a.tolerance) or a.tolerance < 0:
        parser.error("Tolerância inválida" if _PT else "Expected a finite nonnegative tolerance")
    for binary in (a.ffmpeg,a.ffprobe):
        if not shutil.which(binary):
            parser.error(("Ausente " if _PT else "Missing ") + binary)
    check(a.movie.resolve(strict=True),a.seed,a.ffmpeg,a.ffprobe,a.tolerance)
