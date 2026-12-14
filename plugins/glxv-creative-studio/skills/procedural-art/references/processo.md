# Layers, timing and validation

## Reproduce the example on Windows

From the skill directory, use Python with NumPy and PySide6 6.10 or later. The [QPainterPath](https://doc.qt.io/qt-6/qpainterpath.html) API gained `trimmed` and `setCachingEnabled` in 6.10. The example uses QImage in memory without opening windows. For video, locate a trusted FFmpeg build with libx264 and FFprobe.

```powershell
python -B -c "import numpy, PySide6; print(numpy.__version__,PySide6.__version__)"
Get-Command ffmpeg,ffprobe
$job = Join-Path $env:TEMP ('carpas-' + [guid]::NewGuid())
python -B .\scripts\koi.py --out "$job\preview" --width 800 --still-only
if ($LASTEXITCODE) { throw 'Incomplete preview' }
python -B .\scripts\koi.py --out "$job\master" --width 2400 --video-width 1440 --fps 24 --seed 334
if ($LASTEXITCODE) { throw 'Incomplete export' }
python -B .\scripts\check_replay.py "$job\master\Duas-correntes.mp4" --seed 334
if ($LASTEXITCODE) { throw 'Video differs from replay' }
```

You can also supply executable paths with `--ffmpeg` and, during validation, `--ffprobe`. For a quick test, use a video 400 pixels wide at 8 fps. At a 4:5 aspect ratio, a width divisible by 8 keeps both dimensions even. Use fresh destinations. If encoding fails, you can inspect the previously saved SVG and PNG separately.

## Adapt the drawing log

In a working copy alongside `drawbook.py`, this snippet creates a minimal vector study. The construction stroke remains accessible in the hidden group.

```python
from drawbook import Book, curve, oval
book = Book(600, 600, "#102136")
book.layer("Estudo", 1, draft=True)
book.add(oval(300, 300, 170), None, "#67B3AF", 2)
book.layer("Linha", 2, trace=True)
book.add(curve((130, 300), (245, 85, 355, 515, 470, 300)), None, "#FFCE82", 6)
book.layer("Luz", .5)
book.add(oval(300, 300, 20), "#FFECD2")
book.svg("estudo.svg")
```

`Book.add` accepts a path, fill, ink, thickness, opacity, clipping path and timing weight. The fill can be a color or `(x1,y1,x2,y2,cor1,cor2,...)`. The `cost` weight redistributes time within a layer. Use a draft layer, one or more outline layers with `trace=True` and then a regular layer to remove the guides. Reserve unique names valid as SVG IDs and unused output paths for the low-level code.

In `Book.frames`, lines grow according to the distance traveled, fills appear as whole operations and the final frame stays visible for 1.75 s. Allocate time where viewers need to understand a decision. If a fill appears too quickly, split it into strokes that follow the form. Describe a moving mask over finished artwork as a reveal. To document a human drawing session, preserve the actual recording and its timing.

## Interpret the evidence

The generator compares the last raw frame with a redraw of the permanent layers at the same resolution. The PNG receives a separate print grain effect. The SVG contains vectors and clipping paths, and the video uses the clean drawing to prevent flicker.

`check_replay.py` regenerates the example with the specified seed, decodes the MP4 as BGRA and compares color channels on a moving 5 × 5 grid, sampling one pixel per cell in each frame. It tests resolution, format, frame count and mean color deviation. The default threshold of 5 out of 255 applies to this example. Changing the palette, order or seed requires updating the reference. The test cannot assess artistic quality or catch every localized error.

For pauses, check weights, consecutive fill operations and the intended final hold. If colors shift in the MP4, check the matrix, range and conversion during decoding. For cropped images or misaligned bytes, check the [rawvideo parameters](https://ffmpeg.org/ffmpeg-formats.html#rawvideo) and channel order. The implementation uses the BGRA layout of `Format_RGB32` on Windows x64.
