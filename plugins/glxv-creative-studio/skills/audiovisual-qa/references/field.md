# Temporal inspection and detector limitations

In PowerShell, replace `<skill>` with the skill directory before running the commands. If the path contains spaces, quote the entire script path. Use a fresh output directory with a copy of `entrega.mp4`.

```powershell
python <skill>/scripts/scan.py entrega.mp4 --minimum 0.25
ffmpeg -n -i entrega.mp4 -ss 00:00:02.200 -t 0.4 -fps_mode passthrough frame-%04d.png
ffmpeg -n -i entrega.mp4 -ss 2 -t 1 -vn -c:a pcm_s16le trecho.wav
```

The filters flag potential issues using the stream clock. For long recordings, extract overlapping windows, record the offset and preserve presentation timestamps (PTS). Decoding the entire file checks its integrity. Reviewing the full animation requires watching it. Black pixel counts can include fades. Silence might be a pause. If a peak approaches 0 dBFS, inspect the waveform and listen for distortion. Two identical frames may represent a held pose.

- Cadence — Compare PTS differences, duration and frame count. During a pan, track contours across consecutive frames to distinguish camera jitter, light flicker and aliasing in fine patterns. Use 1:1 crops to check for ringing, blocking and banding.
- Body mechanics — Compare the center of mass and joint trajectories, foot contact with a fixed point on the ground, volume, occlusion and interpenetration at extreme poses. A moving camera requires a reference point in the scene.
- Sound — Check for cut-off tails, clicks and drift between transients and on-screen action at the start and end. Check each relevant language and channel. Review subtitles, typography, margins and reading time at the intended display size.
- Retesting — Confirm that the defect is gone and the intended effect survives on both sides of the edit. [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html)
