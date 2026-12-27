"""Offline captions with a local CTranslate2 model. No downloads or overwrites."""

import argparse
import hashlib
import html
import json
import os
from pathlib import Path
import re
import sys
import textwrap

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

RATE = 16000
FORMATS = "wav,flac,mp3,aac,mov,mp4,m4a,3gp,3g2,mj2,matroska,webm,ogg,avi"
EXTENSIONS = ("txt", "srt", "vtt", "json")


def local_path(value):
    path = Path(value).expanduser()
    if str(path).startswith(("//", "\\\\")) or "://" in str(value):
        raise ValueError(("Forneça um caminho local, sem URL ou compartilhamento UNC." if _PT else "Provide a local path without a URL or UNC share."))
    path = path.resolve()
    if str(path).startswith(("//", "\\\\")):
        raise ValueError(("O caminho aponta para um compartilhamento." if _PT else "The path points to a network share."))
    return path


def model_dir(override):
    if override:
        root = local_path(override)
    else:
        cache = Path(os.getenv("XDG_CACHE_HOME", Path.home() / ".cache"))
        hf = Path(os.getenv("HF_HOME", cache / "huggingface"))
        hub = local_path(os.getenv("HF_HUB_CACHE", os.getenv("HUGGINGFACE_HUB_CACHE", hf / "hub")))
        repo = hub / "models--Systran--faster-whisper-base"
        ref = repo / "refs/main"
        if not ref.is_file():
            raise ValueError(("Base ausente no cache. Indique o snapshot local com --model-dir." if _PT else "Base is missing from the cache. Supply a local snapshot with --model-dir."))
        revision = ref.read_text(encoding="ascii").strip()
        if not re.fullmatch("[a-f0-9]{40}", revision):
            raise ValueError(("Referência main inválida. Indique --model-dir." if _PT else "Invalid main reference. Supply --model-dir."))
        root = local_path(repo / "snapshots" / revision)
    # A missing tokenizer can otherwise trigger Tokenizer.from_pretrained.
    for name in ("model.bin", "config.json", "tokenizer.json"):
        file = local_path(root / name)
        if not file.is_file() or not file.stat().st_size:
            raise ValueError((f"Modelo local incompleto. Verifique {name} em {root}." if _PT else f"Incomplete local model. Check {name} in {root}."))
    if not any((root / n).is_file() for n in ("vocabulary.txt", "vocabulary.json")):
        raise ValueError(("Vocabulário local ausente. Confira o snapshot CTranslate2." if _PT else "Local vocabulary missing. Check the CTranslate2 snapshot."))
    return root


def sha256(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def block_network(event, args):
    if event in {"socket.connect", "socket.getaddrinfo", "socket.gethostbyname",
                 "socket.gethostbyaddr", "socket.sendto", "socket.sendmsg"}:
        raise PermissionError((f"Operação de rede bloqueada ({event})." if _PT else f"Network operation blocked ({event})."))


def reject_resource(*_args):
    raise PermissionError(("A mídia requer outro arquivo ou recurso externo." if _PT else "Media requires a separate file or external resource."))


def decode(source, track):
    import av
    previous = av.logging.get_level()
    try:
        av.logging.set_level(av.logging.WARNING)
        with av.logging.Capture() as records:
            result = _decode(source, track)
        if any(level <= av.logging.ERROR or message.lower().startswith(
                ('packet corrupt', 'filesize and duration do not match'))
                for level, _, message in records):
            raise ValueError("Decodificação incompleta." if _PT else "Audio decode incomplete.")
        return result
    finally:
        av.logging.set_level(previous)


def _decode(source, track):
    """Decode only the selected stream. Pass samples, not a path, to Whisper."""
    import av
    import numpy as np

    pcm = bytearray()
    options = {"protocol_whitelist": "none", "format_whitelist": FORMATS}
    with source.open("rb") as file, av.open(
        file, mode="r", container_options=options, io_open=reject_resource
    ) as media:
        if not 0 <= track < len(media.streams.audio):
            raise ValueError((f"Faixa {track} indisponível. Total de faixas de áudio: {len(media.streams.audio)}." if _PT else f"Track {track} unavailable. Audio tracks: {len(media.streams.audio)}."))
        resampler = av.AudioResampler(format="s16", layout="mono", rate=RATE)
        origin = (media.start_time or 0) / av.time_base
        first = None
        elapsed = 0.0
        for frame in media.decode(audio=track):
            if frame.pts is not None:
                if first is None:
                    first = frame.time - elapsed
                if abs(frame.time - first - elapsed) > 0.25:
                    raise ValueError(("Descontinuidade de áudio superior a 250 ms. Normalize a linha do tempo." if _PT else "Audio discontinuity exceeds 250 ms. Normalize the timeline."))
            elapsed += frame.samples / frame.sample_rate
            for out in resampler.resample(frame):
                pcm.extend(out.to_ndarray().tobytes())
        for out in resampler.resample(None):
            pcm.extend(out.to_ndarray().tobytes())
        offset = max(0, round(1000 * (first - origin))) if first is not None else 0
    if not pcm:
        raise ValueError(("Faixa vazia." if _PT else "Empty track."))
    audio = np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0
    if not audio.any():
        raise ValueError(("Faixa silenciosa." if _PT else "Silent track."))
    return audio, offset


def wrap(text):
    return textwrap.wrap(text, width=42, break_long_words=False, break_on_hyphens=False)


def clean(text):
    return " ".join(text.split())


def split_segment(segment):
    """Use word boundaries only when the original segment needs splitting."""
    text = clean(segment.text)
    words = segment.words or []
    if not text:
        return
    if (segment.end - segment.start <= 6 and len(wrap(text)) <= 2
            or not words or clean("".join(w.word for w in words)) != text):
        yield segment.start, segment.end, text
        return
    group = ""
    for word in words:
        if group and word.word[:1].isspace() and (
            word.end - start > 6 or len(wrap(clean(group + word.word))) > 2
            or word.start - end >= 0.7
        ):
            yield start, end, clean(group)
            group = ""
        if not group:
            start = word.start
        group += word.word
        end = word.end
    if clean(group):
        yield start, end, clean(group)


def captions(segments, duration, offset):
    cues = []
    last = 0
    for segment in segments:
        for start, end, text in split_segment(segment):
            if start > duration / 1000 + 0.0005 or end < 0 or end < start:
                raise ValueError("Intervalo fora do áudio." if _PT else "Segment outside audio timeline.")
            left = max(last, int(round(start * 1000)))
            right = min(duration, int(round(end * 1000)))
            if right <= left:
                # Preserve a zero-length trailing word without inventing time.
                if not cues:
                    raise ValueError(("Primeiro intervalo sem duração utilizável." if _PT else "First cue has no usable duration."))
                cues[-1]["text"] += " " + text
                continue
            cues.append(dict(start_ms=offset + left, end_ms=offset + right, text=text))
            last = right
    if not cues:
        raise ValueError(("Nenhuma fala reconhecida. Confira faixa, idioma e nível de áudio." if _PT else "No speech recognized. Check the track, language and audio level."))
    return cues


def stamp(ms, separator):
    hours, rem = divmod(ms, 3600000)
    minutes, rem = divmod(rem, 60000)
    seconds, ms = divmod(rem, 1000)
    return f"{hours:02}:{minutes:02}:{seconds:02}{separator}{ms:03}"


def render(cues, vtt):
    blocks = ["WEBVTT"] if vtt else []
    sep = "." if vtt else ","
    for i, cue in enumerate(cues, 1):
        span = stamp(cue["start_ms"], sep) + " --> " + stamp(cue["end_ms"], sep)
        escaped = html.escape("\n".join(wrap(cue["text"])), quote=False)
        prefix = "" if vtt else f"{i}\n"
        blocks.append(f"{prefix}{span}\n{escaped}")
    return "\n\n".join(blocks) + "\n\n"


def save(paths, contents):
    paths["json"].parent.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for ext, file in paths.items():
            with file.open("xb") as stream:
                created.append(file)
                stream.write(contents[ext].encode("utf-8"))
    except BaseException:
        for file in created:
            file.unlink(missing_ok=True)
        raise


def run(args):
    source = local_path(args.media)
    if not source.is_file():
        raise ValueError(("Arquivo de mídia local ausente." if _PT else "Local media file missing."))
    out = local_path(args.output_dir)
    paths = {ext: out / f"{source.stem}.{ext}" for ext in EXTENSIONS}
    for path in paths.values():
        if path.exists() or path.is_symlink():
            raise FileExistsError((f"Destino ocupado: {path}. Use outra pasta." if _PT else f"Destination in use: {path}. Choose another folder."))
    model_path = model_dir(args.model_dir)
    inputs = [source, model_path / "model.bin", model_path / "config.json",
              model_path / "tokenizer.json"]
    inputs.extend(model_path / name for name in ("vocabulary.txt", "vocabulary.json")
                  if (model_path / name).is_file())
    before = [sha256(item) for item in inputs]
    audio, offset = decode(source, args.audio_track)
    from importlib.metadata import version
    from faster_whisper import WhisperModel

    language = None if args.language == "auto" else args.language
    model = WhisperModel(str(model_path), device="cpu", compute_type="int8",
                         cpu_threads=4, local_files_only=True)
    if not model.model.is_multilingual and language != "en":
        raise ValueError(("Modelo exclusivo para inglês. Para português, use o Base multilíngue." if _PT else "English-only model. For Portuguese use multilingual Base."))
    if language and language not in model.supported_languages:
        raise ValueError(("Idioma incompatível. Para português, use --language pt." if _PT else "Unsupported language. For Portuguese use --language pt."))
    segments, info = model.transcribe(
        audio, task="transcribe", language=language, word_timestamps=True,
        beam_size=5, vad_filter=True, condition_on_previous_text=False
    )
    duration = round(len(audio) * 1000 / RATE)
    cues = captions(segments, duration, offset)
    outputs = {
        "txt": "\n".join(c["text"] for c in cues) + "\n",
        "srt": render(cues, False),
        "vtt": render(cues, True),
    }
    report = {
        "source": source.name, "source_sha256": before[0], "audio_track": args.audio_track,
        "audio_ms": duration, "offset_ms": offset, "language_requested": args.language,
        "language": info.language, "language_probability": None if language else float(info.language_probability),
        "model_dir_name": model_path.name, "model_sha256": before[1],
        "device": "cpu", "compute_type": model.model.compute_type, "cpu_threads": 4,
        "beam_size": 5, "vad": True, "local_files_only": True, "hf_hub_offline": True,
        "python": sys.version.split()[0],
        "packages": {p: version(p) for p in ("faster-whisper", "ctranslate2", "av", "onnxruntime", "numpy")},
        "sha256": {k: hashlib.sha256(v.encode("utf-8")).hexdigest() for k, v in outputs.items()},
        "cues": cues,
    }
    outputs["json"] = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    if before != [sha256(item) for item in inputs]:
        raise ValueError("Entrada alterada." if _PT else "Input changed during transcription.")
    save(paths, outputs)
    print((f"{info.language} | {duration} ms | {len(cues)} blocos | {paths['json']}" if _PT else f"{info.language} | {duration} ms | {len(cues)} cues | {paths['json']}"))


def main():
    parser = argparse.ArgumentParser(description=("Gere legendas offline com um modelo CTranslate2 local, sem baixar ou sobrescrever arquivos." if _PT else __doc__))
    parser.add_argument("media", help=("Arquivo local de áudio ou vídeo" if _PT else "Local audio or video file"))
    parser.add_argument("--output-dir", required=True, help=("Pasta para TXT, SRT, VTT e JSON" if _PT else "Output folder for TXT, SRT, VTT and JSON"))
    parser.add_argument("--model-dir", help=("Snapshot CTranslate2 local. Padrão: Base em cache" if _PT else "Local CTranslate2 snapshot. Defaults to cached Base"))
    parser.add_argument("--language", default="auto", help=("auto, pt, en ou outro código Whisper" if _PT else "auto, pt, en or another Whisper code"))
    parser.add_argument("--audio-track", type=int, default=0, help=("Índice entre as faixas de áudio, a partir de 0" if _PT else "Zero-based audio track index"))
    args = parser.parse_args()
    os.environ.update(HF_HUB_OFFLINE="1", HF_HUB_DISABLE_TELEMETRY="1",
                      HF_HUB_DISABLE_IMPLICIT_TOKEN="1", HF_HUB_DISABLE_XET="1")
    sys.addaudithook(block_network)
    try:
        run(args)
    except (ValueError, OSError, RuntimeError, ImportError) as error:
        parser.exit(1, (f"Falha: {error}\n" if _PT else f"Failed: {error}\n"))


if __name__ == "__main__":
    main()
