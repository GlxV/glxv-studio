---
name: benchmark-methodology
description: "Design, run, or interpret reproducible benchmarks, A/B comparisons, regressions, latency percentiles, frame times, and 1% lows. Use to determine the magnitude of a change or the reliability of a measurement. Use performance-profiling to locate the cause in a trace."
---

# Reproducible Benchmarks

Define the decision, independent unit, and meaningful difference before looking at the numbers. Preserve verifiable functional output and the same amount of work. Keep raw results for each run and record versions, machine, configuration, order, and uncontrolled factors.

- For repetitions, warmup, pairing, or JMH, see [experimental design](references/design.md).
- To summarize CSV data by batch or frame interval, see [metrics and format](references/metrics.md). With Python 3.10+, run `python -B scripts/measurements.py bench.csv` or `python -B scripts/measurements.py frames.csv --frames-ms MsBetweenPresents`.

Compare variability across runs, trends over time, and distribution tails. Retain outliers. Present a filtered analysis only if you disclose the criterion, excluded observations, and full result. If controls or repetitions were insufficient, report the observation and uncertainty. A single variant establishes a local baseline.

**Example** · “Did the patch improve the 1% low?” Reproduce the same route, alternate versions, confirm which interval the CSV measures, and compare paired runs. If the capture mixed menus and gameplay in different proportions, recapture the measurement window before attributing the change to the patch.
