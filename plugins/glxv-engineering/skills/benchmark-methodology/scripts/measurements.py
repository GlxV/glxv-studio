"""Summarize fixed batches or one column of frame intervals (ms). No third-party packages."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import fmean, median

_locale = Path(__file__).resolve().parent / "../../../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

def distribution(values):
    ordered = sorted(values)

    def percentile(p):
        return ordered[math.ceil(len(values) * p / 100) - 1]

    center = median(values)
    return {"n": len(values), "mean": fmean(values), "median": center,
            "mad": median(abs(x - center) for x in values),
            "p95": percentile(95), "p99": percentile(99), "max": ordered[-1]}


def positive(value):
    n = float(value)
    if not math.isfinite(n) or n <= 0:
        raise ValueError(f"expected finite positive number, got {value!r}")
    return n


def summarize(stream, frames=None):
    reader = csv.DictReader(stream, strict=True)
    required = {frames} if frames else {"run", "phase", "iteration", "elapsed_ns", "operations"}
    keys = reader.fieldnames or []
    if len(keys) != len(set(keys)) or not required.issubset(keys):
        raise ValueError(f"expected unique columns including {sorted(required)}")
    runs = {}
    seen = set()
    operations = None
    skipped = 0
    for row in reader:
        if None in row or None in row.values():
            raise ValueError(f"uneven CSV row at line {reader.line_num}")
        if frames:
            runs.setdefault("capture", []).append(positive(row[frames]))
            continue
        name, phase = row["run"].strip(), row["phase"]
        iteration = int(row["iteration"])
        key = (name, iteration)
        if not name or iteration < 0 or key in seen or phase not in ("warmup", "measure"):
            raise ValueError(f"invalid run, iteration or phase at line {reader.line_num}")
        seen.add(key)
        size = int(row["operations"])
        elapsed = positive(row["elapsed_ns"])
        if size <= 0 or operations not in (None, size):
            raise ValueError("need a single fixed positive batch size")
        operations = size
        values = runs.setdefault(name, [])
        if phase == "warmup":
            if values:
                raise ValueError(f"warmup after measurements in {name}")
            skipped += 1
        else:
            values.append(positive(elapsed / size))
    if not runs or not all(runs.values()):
        raise ValueError("need measured samples in every run")
    if frames:
        times = sorted(runs["capture"], reverse=True)
        tail = math.ceil(len(times) / 100)
        return {"frames_ms": distribution(times), "fps": 1000 / fmean(times),
                "slowest_1pct_fps": 1000 / fmean(times[:tail]) if len(times) >= 100 else None}
    values = [x for run in runs.values() for x in run]
    centers = {key: median(run) for key, run in runs.items()}
    overall = median(centers.values())
    sizes = [len(run) for run in runs.values()]
    return {"runs": len(runs), "samples": len(values), "warmups_excluded": skipped,
            "operations_per_batch": operations, "balanced": min(sizes) == max(sizes),
            "batch_averages_ns_per_op": distribution(values),
            "run_medians_ns_per_op": centers, "median_of_medians": overall,
            "mad_of_medians": median(abs(x - overall) for x in centers.values())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=("Resuma lotes fixos ou uma coluna de intervalos entre quadros em ms. Sem pacotes externos." if _PT else __doc__))
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--frames-ms", metavar="COLUMN", help=("uma captura homogênea, coluna de intervalos em ms" if _PT else "one homogeneous frame capture, interval column in ms"))
    args = parser.parse_args()
    try:
        with args.csv_path.open(encoding="utf-8-sig", newline="") as data:
            print(json.dumps(summarize(data, args.frames_ms), allow_nan=False, indent=2))
    except (csv.Error, OSError, ValueError, OverflowError) as exc:
        parser.error(str(exc))
