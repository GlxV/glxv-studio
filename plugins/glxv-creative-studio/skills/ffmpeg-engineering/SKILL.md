---
name: ffmpeg-engineering
description: "Convert, repair or package media with FFmpeg and FFprobe while controlling quality, color, timestamps and synchronization."
---

# FFmpeg and FFprobe

Verify the path and version of both installed tools. Inspect the container, streams, time base, rotation, start time, duration, color tags, audio and subtitle dispositions before choosing a command. Preserve the input and write to a new output with `-n`. Prefer remuxing when the destination accepts the codecs and no filtering is needed. Stream copy cuts may depend on keyframes.

Map tracks explicitly. Use [inspect_media.py](scripts/inspect_media.py) to inventory streams, fully decode video and audio and optionally analyze PTS. Compare the result with the intended output, including sync at two widely separated points, orientation, color and size in bytes. Keep stderr and reject truncated output. Local decoding cannot establish platform acceptance.

[Encoding decisions and Windows commands](references/field.md)

**Example** — Check whether this MOV can become an MP4 without re-encoding and verify the output.
