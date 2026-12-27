"""Inspect effective Java class headers and classpath collisions without loading classes."""
import argparse
import json
import re
import struct
import sys
from pathlib import Path
from zipfile import BadZipFile, ZipFile

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def multi_release(jar):
    try:
        with jar.open("META-INF/MANIFEST.MF") as stream:
            data = stream.read(1_048_577)
    except KeyError:
        return False
    if len(data) > 1_048_576:
        raise ValueError("oversized manifest")
    normalized = data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    main, separator, _ = normalized.partition(b"\n\n")
    if main and not separator and not main.endswith(b"\n"):
        raise ValueError("Unterminated main manifest attribute")
    return b"multi-release: true" in main.replace(b"\n ", b"").lower().splitlines()


def effective(jar, release):
    multi = release >= 9 and multi_release(jar)
    versions = {}
    seen = set()
    for info in jar.infolist():
        name = info.filename
        if not name.endswith(".class"):
            continue
        if name in seen:
            raise ValueError(f"duplicate ZIP entry: {name}")
        seen.add(name)
        version = 0
        if name.startswith("META-INF/"):
            match = re.fullmatch(r"META-INF/versions/([1-9]\d*)/(.+\.class)", name)
            if not (multi and match and 9 <= int(match[1]) <= release):
                continue
            version, name = int(match[1]), match[2]
        if name == "module-info.class":
            continue  # This is a classpath scan, not a module-path resolution.
        if name not in versions or versions[name][0] < version:
            versions[name] = (version, info)
    return versions


def analyze(paths, release):
    owners = {}
    result = {"release": release, "jars": [], "issues": 0, "examples": []}

    def issue(message):
        result["issues"] += 1
        if len(result["examples"]) < 12:
            result["examples"].append(message)

    for path in paths:
        with ZipFile(path) as jar:
            items = effective(jar, release)
            maximum = 0
            for name, (_, info) in items.items():
                with jar.open(info) as stream:
                    header = stream.read(8)
                if len(header) != 8 or header[:4] != b"\xca\xfe\xba\xbe":
                    raise ValueError(f"bad class header: {info.filename}")
                minor, major = struct.unpack(">HH", header[4:])
                maximum = max(maximum, major)
                if major < 45 or major > release + 44:
                    issue(f"{path.name}!{info.filename}: major {major} outside target")
                if major >= 56 and minor != 0:
                    issue(f"{path.name}!{name}: minor {minor} (65535 requires matching preview JVM)")
                if name in owners:
                    issue(f"{name}: {owners[name]} and {path.name}")
                else:
                    owners[name] = path.name
            result["jars"].append({"file": path.name, "classes": len(items), "max_major": maximum or None})
    return result


def main():
    parser = argparse.ArgumentParser(description=("Inspecione cabeçalhos efetivos das classes Java e colisões no classpath sem carregar classes." if _PT else __doc__))
    parser.add_argument("--release", type=int, required=True, help=("versão de destino do Java, como 17" if _PT else "target Java feature, e.g. 17"))
    parser.add_argument("jars", nargs="+", type=Path)
    args = parser.parse_args()
    if args.release < 8:
        parser.error(("use Java 8 ou posterior" if _PT else "target Java 8 or later"))
    try:
        report = analyze(args.jars, args.release)
    except (OSError, ValueError, BadZipFile, RuntimeError) as exc:
        parser.error(str(exc))
    print(json.dumps(report))
    return 1 if report["issues"] else 0


if __name__ == "__main__":
    sys.exit(main())
