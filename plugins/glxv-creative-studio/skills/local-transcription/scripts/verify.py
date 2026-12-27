"""Check a local-transcription export independently, optionally against scripted speech."""

import argparse
import hashlib
import html
import json
import math
from pathlib import Path
import re

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def require(ok, message):
    if not ok:
        raise ValueError(message)


def stamp(token, separator):
    match = re.fullmatch(r"(\d{2,}):([0-5]\d):([0-5]\d)" + re.escape(separator) + r"(\d{3})", token)
    require(match, (f"Tempo inválido: {token}" if _PT else f"Invalid timestamp: {token}"))
    h, m, s, ms = map(int, match.groups())
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def parse(data, fmt):
    blocks = data.strip().split("\n\n")
    if fmt == "vtt":
        require(blocks.pop(0) == "WEBVTT", ("Cabeçalho WebVTT ausente." if _PT else "Missing WebVTT header."))
    cues = []
    for number, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if fmt == "srt":
            require(lines.pop(0) == str(number), (f"Índice SRT inválido no bloco {number}." if _PT else f"Invalid SRT index at cue {number}."))
        start, end = lines.pop(0).split(" --> ")
        text = html.unescape(" ".join(lines)).strip()
        require(text, (f"Texto vazio no bloco {number}." if _PT else f"Empty text in cue {number}."))
        sep = "," if fmt == "srt" else "."
        cues.append(dict(start_ms=stamp(start, sep), end_ms=stamp(end, sep), text=text))
    return cues


def check(media, folder, reference):
    def path(ext):
        return folder / f"{media.stem}.{ext}"

    report = json.loads(path("json").read_text(encoding="utf-8"))
    with media.open("rb") as f:
        require(hashlib.file_digest(f, "sha256").hexdigest() == report["source_sha256"], ("Mídia alterada." if _PT else "Media changed."))
    cues = report["cues"]
    require(cues, ("Nenhuma legenda." if _PT else "No captions."))
    previous = report["offset_ms"]
    limit = previous + report["audio_ms"]
    for i, cue in enumerate(cues, 1):
        require(previous <= cue["start_ms"] < cue["end_ms"] <= limit, (f"Intervalo inválido no bloco {i}." if _PT else f"Invalid interval at cue {i}."))
        previous = cue["end_ms"]
    for ext in ("txt", "srt", "vtt"):
        raw = path(ext).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == report["sha256"][ext], (f"Hash divergente em {ext}." if _PT else f"Hash mismatch in {ext}."))
        data = raw.decode("utf-8").replace("\r\n", "\n")
        if ext == "txt":
            require(data.splitlines() == [c["text"] for c in cues], ("TXT divergente." if _PT else "TXT mismatch."))
        else:
            require(parse(data, ext) == cues, (f"Texto ou intervalos divergentes em {ext}." if _PT else f"Text or timing mismatch in {ext}."))
    result = {"source": media.name, "language": report["language"], "cues": len(cues),
              "hashes_match": True, "txt_srt_vtt_match": True, "time_bounds_ok": True}
    if reference:
        expected = json.loads(reference.read_text(encoding="utf-8-sig"))
        require(len(expected) == len(cues), ("Referência requer um bloco por frase." if _PT else "Reference needs one cue per sentence."))
        errors = []
        for i, (cue, ref) in enumerate(zip(cues, expected), 1):
            require(cue["text"] == ref["text"], (f"Texto diferente do roteiro no bloco {i}." if _PT else f"Script text differs at cue {i}."))
            require(all(math.isfinite(ref[k]) for k in ('start', 'end')) and
                    0 <= ref['start'] < ref['end'], 'Invalid reference interval')
            errors.append({k + "_ms": round(cue[k + "_ms"] - 1000 * ref[k], 3) for k in ("start", "end")})
        result.update(exact_reference=True, words=sum(len(c["text"].split()) for c in cues),
                      delta_caption_minus_clip=errors,
                      max_abs_delta_ms=max(abs(v) for e in errors for v in e.values()))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=("Valide uma exportação de legendas de forma independente, com um roteiro opcional." if _PT else __doc__))
    parser.add_argument("media", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--reference", type=Path, help=("Roteiro de teste em JSON, um intervalo por frase" if _PT else "Test script in JSON, one interval per sentence"))
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.media, args.output_dir, args.reference), indent=2, ensure_ascii=False))
    except (ValueError, OSError, IndexError, TypeError, KeyError) as error:
        parser.exit(1, (f"Falha: {error}\n" if _PT else f"Failed: {error}\n"))
