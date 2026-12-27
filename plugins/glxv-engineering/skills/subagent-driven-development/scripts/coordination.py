"""Local plan workspace, task extraction and committed review package."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

MAX_BYTES = 8 * 1024 * 1024
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.*)$")
TASK = re.compile(r"^(?:Task|Tarefa)\s+([1-9][0-9]*)(?=$|[\s:.)—–-])", re.I)


def brief(text, number):
    """Parse the documented ATX subset, without treating code as headings."""
    fence = None
    headings = []
    lines = text.splitlines(keepends=True)
    tasks = {}
    for index, line in enumerate(lines):
        if fence:
            if fence.fullmatch(line.rstrip()):
                fence = None
            continue
        start = FENCE.match(line)
        if start:
            token = start[1]
            fence = re.compile(r" {0,3}" + re.escape(token[0]) + "{%d,}" % len(token))
            continue
        heading = HEADING.match(line)
        if not heading:
            continue
        level = len(heading[1])
        headings.append((index, level))
        task = TASK.match(heading[2])
        if task:
            n = int(task[1])
            if n in tasks:
                raise ValueError(f"Duplicate task {n}.")
            tasks[n] = (index, level)
    if fence:
        raise ValueError("Unclosed code fence.")
    if number not in tasks:
        raise ValueError(f"Missing task {number}.")
    if len({level for _, level in tasks.values()}) != 1:
        raise ValueError("Use the same heading depth for every task.")
    begin, depth = tasks[number]
    first = min(i for i, _ in tasks.values())
    end = next((i for i, level in headings if i > begin and level <= depth), len(lines))
    if not "".join(lines[begin + 1:end]).strip():
        raise ValueError("The task has no body.")
    return "".join(lines[:first] + lines[begin:end]).encode("utf-8")


def review(base, head, scratch):
    for sha in (base, head):
        if not re.fullmatch(r"(?:[a-f0-9]{40}|[a-f0-9]{64})", sha):
            raise ValueError("Supply full lowercase commit hashes.")
    if base == head:
        raise ValueError("Empty commit range.")
    os.environ.update(GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0")
    git = ["git", "--no-pager", "--no-replace-objects", "--no-optional-locks",
           "-c", "color.ui=false", "-c", "core.fsmonitor=false"]
    for sha in (base, head):
        kind = subprocess.check_output(git + ["cat-file", "-t", sha], timeout=15)
        if kind.strip() != b"commit":
            raise ValueError("Expected commit objects.")
    subprocess.run(git + ["merge-base", "--is-ancestor", base, head], check=True, timeout=30)
    diff = ["diff", "--no-ext-diff", "--no-textconv", "--no-color"]
    commands = [
        ("Commits", ["log", "--no-show-signature", "--format=%h %s", base+".."+head, "--"]),
        ("Files", diff + ["--stat", base, head, "--"]),
        ("Diff", diff + ["-U10", base, head, "--"]),
    ]
    with tempfile.TemporaryFile(dir=scratch) as stream:
        stream.write(f"Committed range only: {base}..{head}\n".encode())
        for label, command in commands:
            stream.write(f"\n## {label}\n".encode())
            stream.flush()
            subprocess.run(git + command, stdout=stream, check=True, timeout=60)
            stream.seek(0, 2)
            if stream.tell() > MAX_BYTES:
                raise ValueError("Package exceeds 8 MiB. Review by component.")
        stream.seek(0)
        return stream.read()


def require_regular(path, directory=False):
    info = path.lstat()
    valid = stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode)
    if not valid or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError("Refusing link or unexpected path type.")


def write_new(path, data, ledger=False):
    try:
        with path.open("xb") as output:
            output.write(data)
    except FileExistsError:
        require_regular(path)
        with path.open("rb") as old:
            same = old.readline(len(data) + 1) == data if ledger else old.read(len(data)+1) == data
        if not same:
            raise ValueError(f"Existing {path.name} conflicts with this run.")


def main():
    parser = argparse.ArgumentParser(description=("Crie um espaço de trabalho local, extraia tarefas e prepare um pacote de revisão do commit." if _PT else __doc__), allow_abbrev=False)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--scratch", type=Path, required=True)
    parser.add_argument("--run-id", default="default")
    modes = parser.add_subparsers(dest="mode", required=True)
    modes.add_parser("workspace")
    modes.add_parser("brief").add_argument("number", type=int)
    package = modes.add_parser("review")
    package.add_argument("base")
    package.add_argument("head")
    args = parser.parse_args()
    # Inspect the supplied entries before resolve() follows links or junctions.
    require_regular(args.scratch, directory=True)
    require_regular(args.plan)
    root = args.scratch.resolve(strict=True)
    plan = args.plan.resolve(strict=True)
    require_regular(root, directory=True)
    require_regular(plan)
    if plan.stat().st_size > MAX_BYTES:
        raise ValueError("Plan exceeds 8 MiB.")
    raw = plan.read_bytes()
    text = raw.decode("utf-8-sig")
    if not text.strip() or "\0" in text:
        raise ValueError("Expected a non-empty UTF-8 plan.")
    identity = json.dumps([str(Path.cwd().resolve()), str(plan),
                           hashlib.sha256(raw).hexdigest(), args.run_id])
    key = hashlib.sha256(identity.encode()).hexdigest()
    folder = root / ("glxv-" + key[:20])
    name = "progress.md"
    data = None
    if args.mode == "brief":
        data = brief(text, args.number)
        name = f"task-{args.number}.md"
    elif args.mode == "review":
        data = review(args.base, args.head, root)
        name = f"review-{args.base[:12]}-{args.head[:12]}.diff"
    folder.mkdir(exist_ok=True)
    require_regular(folder, directory=True)
    write_new(folder / "progress.md", f"# GLXV {key} {identity}\n".encode(), ledger=True)
    if data is not None:
        write_new(folder / name, data)
    print(json.dumps({"workspace": str(folder), "file": str(folder / name), "id": key}))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        sys.exit(2)
