# Encoding decisions and Windows commands

In PowerShell, replace `<skill>` with the skill directory before running the commands. If the path contains spaces, quote the entire script path. Use local inputs and unused output paths.

```powershell
Get-Command ffmpeg,ffprobe | Select-Object Name,Source
ffmpeg -version | Select-Object -First 1
ffprobe -v error -show_streams -show_format -of json input.mov
ffmpeg -nostdin -n -i input.mov -map 0:v:0 -map '0:a:0?' -c copy -movflags +faststart remux.mp4
ffmpeg -nostdin -n -i sdr.mkv -map 0:v:0 -map '0:a:0?' -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart review.mp4
python <skill>/scripts/inspect_media.py review.mp4 --pts
```

The examples select the first video stream and the first audio stream if present. Reassess attachments, cover art, languages, subtitles and chapters before excluding streams. For WhatsApp and Discord, confirm the current account limit and test on the target platform. For YouTube, preserve the master and the original resolution, cadence and color. H.264 + AAC in MP4 with even dimensions is a starting point for SDR distribution. H.265 or AV1 require decoding support at the destination. A listed NVENC encoder may fail with the current driver or session. Encode a sample and compare artifacts, size and elapsed time. CRF and CQ values are not numerically equivalent.

For VFR, examine PTS differences in presentation order. A mismatch between `avg_frame_rate` and `r_frame_rate` is only a clue. To retain VFR, check the output of `-fps_mode passthrough` and the muxer time base. For intentional CFR, use the `fps` filter and count dropped and duplicated frames. A constant offset suggests an initial delay. For increasing drift, check clocks, sample rate and FPS interpretation. Sync using events you can hear and see.

Do not replace HDR tags with BT.709 without converting the transfer function, primaries, matrix and range. For HDR → SDR, validate tone mapping, bit depth and clipping on a suitable monitor. For a hard size limit, estimate video bits per second from bytes × 8 / duration, subtract the audio bitrate and an allowance for muxing overhead, then measure after encoding and adjust. CRF cannot guarantee file size. [FFmpeg manual](https://ffmpeg.org/ffmpeg.html) · [FFprobe](https://ffmpeg.org/ffprobe.html)
