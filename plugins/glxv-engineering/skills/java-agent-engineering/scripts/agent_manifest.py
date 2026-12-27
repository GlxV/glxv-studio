"""Check a Java startup agent's main manifest and entry class without executing the JAR."""
import argparse
import json
from pathlib import Path
from zipfile import BadZipFile, ZipFile

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def inspect(path, expected):
    with ZipFile(path) as jar:
        names = jar.namelist()
        key = "META-INF/MANIFEST.MF"
        if names.count(key) != 1:
            raise ValueError("expected one canonical manifest")
        with jar.open(key) as entry:
            raw = entry.read(1_048_577)
        if len(raw) > 1_048_576:
            raise ValueError("oversized manifest")
        normalized = raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")
        main, separator, _ = normalized.partition(b"\n\n")
        if main and not separator and not main.endswith(b"\n"):
            raise ValueError("Unterminated main manifest attribute")
        fields = {}
        for line in main.replace(b"\n ", b"").decode("utf-8").splitlines():
            name, sep, value = line.partition(": ")
            if not name or not sep or name.lower() in fields:
                raise ValueError("malformed or duplicate main attribute")
            fields[name.lower()] = value
        premain = fields.get("premain-class", "")
        if not premain or "/" in premain or any(not part for part in premain.split(".")):
            raise ValueError("missing or invalid Premain-Class in main section")
        if expected is not None and premain != expected:
            raise ValueError(f"Premain-Class differs from {expected}")
        main_class = premain.replace(".", "/") + ".class"
        if names.count(main_class) != 1:
            raise ValueError("expected exactly one base entry for the agent in this JAR")
        with jar.open(main_class) as entry:
            if entry.read(4) != b"\xca\xfe\xba\xbe":
                raise ValueError("bad agent class magic")
        flags = ("can-redefine-classes", "can-retransform-classes", "can-set-native-method-prefix")
        return {"premain": premain, "capabilities_requested": [k for k in flags if
                fields.get(k, "").lower() == "true"], "boot_class_path": "boot-class-path" in fields,
                "class_path": "class-path" in fields, "dynamic_entry": "agent-class" in fields,
                "multi_release": fields.get("multi-release", "").lower() == "true"}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=("Confira o manifesto principal e a classe de entrada de um agente Java sem executar o JAR." if _PT else __doc__))
    parser.add_argument("jar", type=Path)
    parser.add_argument("--expect", help=("nome binário esperado, como net.example.Agent" if _PT else "expected binary name, e.g. net.example.Agent"))
    args = parser.parse_args()
    try:
        print(json.dumps(inspect(args.jar, args.expect)))
    except (OSError, ValueError, BadZipFile, RuntimeError) as exc:
        parser.error(str(exc))
