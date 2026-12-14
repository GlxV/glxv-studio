# Offline operation on Windows

## Locate the model

The script resolves `models--Systran--faster-whisper-base\refs\main` and opens `snapshots\<revision>` under the same repository directory. It looks for the Hub root in `HF_HUB_CACHE`, then `HUGGINGFACE_HUB_CACHE`, then `HF_HOME\hub` or the default user cache. A link with an apparent size of zero may point to a valid file. Run `Get-FileHash` on the link itself to test readability.

To select a trusted multilingual snapshot without changing the cache, pass the directory containing `model.bin`, `config.json`, `tokenizer.json` and either `vocabulary.txt` or `vocabulary.json`. A standalone Whisper `.pt` file will not work. The `small.en` variant only accepts `--language en`.

```powershell
$repo = "$HOME\.cache\huggingface\hub\models--Systran--faster-whisper-base"
$rev = (Get-Content -Raw -LiteralPath "$repo\refs\main").Trim()
$modelo = "$repo\snapshots\$rev"
Get-FileHash -LiteralPath "$modelo\model.bin" -Algorithm SHA256
& $py -I -B -X utf8 "$skill\scripts\transcribe.py" $entrada --output-dir $saida --model-dir $modelo
```

## Troubleshooting

| Symptom | Action |
|---|---|
| The user requested offline work and components are missing | Check the environment and local snapshots. Identify any missing file or package. Avoid fetching weights, retrieving tokens or contacting remote services. |
| `metadata_errors` when passing media directly to Faster Whisper | Use the skill script. It opens the file with PyAV, decodes the track to 16 kHz mono and supplies samples to the model. |
| Missing audio, silence or no speech | Check the track with `ffprobe -v error -select_streams a -show_entries stream=index,codec_name:stream_tags=language -of json $entrada`. Use the zero-based position in the audio list. The voice activity filter can miss quiet speech. |
| Media rejected | Prefer self-contained files such as WAV, MP3, FLAC, MP4, M4A, MKV, WebM or Ogg. External playlists, URLs and UNC paths are rejected. Memory usage grows with media duration. Split long files into temporary copies and preserve offsets as needed. |
| Discontinuity over 250 ms | Confirm the PTS and normalize a copy with the correct timeline. The script accounts for a positive initial track delay when PTS are available. |
| Destination in use or hash mismatch | Preserve the originals. Generate a new version in another directory and compare before replacing anything. |

## Verify

`verify.py` rereads SRT and VTT as UTF-8 and checks timing, text, order, limits and hashes against the JSON and TXT files. A nonzero exit code indicates failure. The comparison detects changes after export, including legitimate editorial adjustments.

For test audio with one sentence per cue, add `--reference roteiro.json`. Use a list of objects such as `[{"start":0.5,"end":3.6,"text":"O sol nasceu atrás das montanhas."}]`, with times in seconds. Verification requires identical text and segmentation and reports the difference in milliseconds at each boundary. Assess the differences against the available reference.

Segmentation uses word timestamps to aim for at most two lines of 42 characters each and six seconds per cue. Check passages with fast speech, long words or incomplete alignment. The JSON follows model timestamps. Review sync before publication.

## Dependencies

To rebuild in a **new** Python 3.13 x64 environment on Windows, use the 24 verified wheels in a local directory and the [version and hash list](requirements-win-py313.txt). Set `$novo` to an unused path and `$wheels` to the wheel directory.

```powershell
if (Test-Path -LiteralPath $novo) { throw 'Choose a new folder.' }
py -3.13 -I -B -m venv $novo
$pythonNovo = "$novo\Scripts\python.exe"
& $pythonNovo -I -B -m pip --isolated --disable-pip-version-check --no-cache-dir install --no-index --only-binary=:all: --require-hashes --find-links $wheels -r "$skill\references\requirements-win-py313.txt"
if ($LASTEXITCODE -eq 0) {
    & $pythonNovo -I -B -m pip --isolated --disable-pip-version-check --no-cache-dir check
}
```

This inventory covers the tested Python version and platform. Weights and wheels remain outside the plugin. To upgrade, validate the new environment and a control transcription before switching. To roll back, point `$py` and `--model-dir` to the previous versions.
