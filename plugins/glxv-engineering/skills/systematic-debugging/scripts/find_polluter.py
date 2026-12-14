"""Locate the first process after which a file appears. Preview by default."""
import argparse
import json
import math
import os
from pathlib import Path
import shutil
import subprocess
import sys

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def emit(status, **data):
    print(json.dumps({"status": status, **data}, ensure_ascii=True), flush=True)


def present(path):
    try:
        path.lstat()  # Include dangling links.
    except FileNotFoundError:
        return False
    return True


def relative(value):
    path = Path(value)
    if path.anchor or ".." in path.parts or not path.parts or ":" in value:
        raise ValueError("Use a non-empty path relative to the current directory.")
    return path


def main(argv):
    parser = argparse.ArgumentParser(description=("Localize o primeiro processo após o qual surge um arquivo. Por padrão, apenas exibe o plano." if _PT else __doc__), allow_abbrev=False)
    parser.add_argument("target", help=("Deve estar ausente antes do primeiro teste" if _PT else "Expected absent before the first test"))
    parser.add_argument("pattern", help=("Padrão entre aspas, como tests/**/test_*.py" if _PT else "Quoted glob, e.g. tests/**/test_*.py"))
    parser.add_argument("--run", action="store_true",
                        help=("Execute testes confiáveis. Acrescente -- executável [args] {test}" if _PT else "Run trusted tests. Append -- executable [args] {test}"))
    parser.add_argument("--timeout", type=float, default=120, help=("Segundos por processo de teste" if _PT else "Seconds per test process"))
    separator = argv.index("--") if "--" in argv else len(argv)
    options = parser.parse_args(argv[:separator])
    command = argv[separator + 1:]
    if not math.isfinite(options.timeout) or options.timeout <= 0:
        raise ValueError("Timeout must be finite and positive.")
    if command and not options.run:
        raise ValueError("Preview does not take a command. Use --run after reviewing the tests.")
    root = Path.cwd().resolve()
    target = root / relative(options.target)
    if not target.parent.resolve().is_relative_to(root) or present(target):
        raise ValueError("Target already exists or is outside the working directory.")
    pattern = relative(options.pattern)
    tests = []
    for file in sorted(root.glob(str(pattern))):
        if not file.is_file():
            continue
        if file.is_symlink() or not file.resolve(strict=True).is_relative_to(root):
            raise ValueError("Test resolves through an unsafe link.")
        tests.append("." + os.sep + str(file.relative_to(root)))
    if not tests:
        raise ValueError("Pattern selected no test files.")
    if not options.run:
        emit("preview", tests=tests)
        return 0
    if command[1:].count("{test}") != 1 or not command or command[0] == "{test}":
        raise ValueError("Expected -- executable [args] {test} with one standalone {test}.")
    program = shutil.which(command[0])
    if not program or Path(program).suffix.lower() in {".bat", ".cmd"}:
        raise ValueError("Use a trusted executable, not a shell wrapper.")
    command[0] = str(Path(program).resolve(strict=True))
    for index, file in enumerate(tests, 1):
        if present(target):
            raise ValueError("Target appeared between tests. Check for background writers.")
        args = [file if part == "{test}" else part for part in command]
        try:
            process = subprocess.run(args, stdin=subprocess.DEVNULL, stdout=sys.stderr,
                                     timeout=options.timeout, shell=False, check=False)
        except subprocess.TimeoutExpired:
            emit("timeout", test=file, observed=present(target))
            return 2
        if present(target):
            emit("observed", test=file, returncode=process.returncode, checked=index)
            return 1
        if process.returncode:
            emit("runner-failed", test=file, returncode=process.returncode)
            return 2
    emit("clean", checked=len(tests))
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, ValueError, RuntimeError, OverflowError) as exc:
        emit("error", reason=str(exc))
        sys.exit(2)
