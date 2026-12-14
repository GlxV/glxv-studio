---
name: audiovisual-qa
description: "Pinpoint visual and audio defects with timestamps, verify integrity and distinguish spot checks from continuous playback."
---

# Audiovisual QA

Define the deliverable, intended frame rate and events you can use to check sync. If the session actually supports video with audio, use a compatible file. Otherwise, combine local decoding, temporal analysis and dense sampling around events. State whether you inspected frames, listened to excerpts or watched the entire stream. The model identifier alone cannot establish video access.

Run [scan.py](scripts/scan.py) to screen the first video and audio streams for black frames, freezes, silence and possible digital clipping. Compare alerts with intentional pauses and expected motion. Record the time, evidence, severity, possible cause and fix. If the request allows, render again and repeat both the segment check and final validation.

[Temporal inspection and detector limitations](references/field.md)

**Example** — Investigate a freeze midway through the animation and audio that ends before the video.
