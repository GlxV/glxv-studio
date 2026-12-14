# Measurement contract

The [summary tool](../scripts/measurements.py) reads UTF-8 CSV with comma delimiters, a decimal point, and a single header row. It produces JSON or exits with code 2 for invalid data. Use one variant per file. Compare results by run when samples are time-dependent.

## Batches

```csv
run,phase,iteration,elapsed_ns,operations
a,warmup,0,9999,10
a,measure,1,10,10
a,measure,2,30,10
b,measure,0,90,10
```

`iteration` must be unique within each run, including warmup. The program rejects duplicates, unknown phases, warmup after measurement, runs without measurements, nonfinite or nonpositive times, and unequal batch sizes. Each sample is `elapsed_ns / operations`. Measurement excludes `warmup` rows.

- `batch_averages_ns_per_op` summarizes all batch averages. The example median is 3 ns/op.
- `run_medians_ns_per_op` gives 2 and 9. `median_of_medians` gives 5.5 ns/op because each run carries equal weight. `balanced=false` flags unequal batch counts. Investigate the reason before combining results.
- MAD is the median absolute deviation from the median, without a scale factor. Mean, median, and maximum answer different questions. P95 and p99 use one-based rank `ceil(p × n)`. They may equal the maximum in small samples.

## Frames

Use `--frames-ms NOME` only for positive intervals in milliseconds from a homogeneous, ordered capture already trimmed to the desired window. The script does not separate processes, swap chains, windows, or frame types. Confirm the meaning of the [source column](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md). Record dropped or missing frames separately.

`fps` is `1000 / mean interval`. In this tool, `slowest_1pct_fps` is `1000 / mean of the ceil(n/100) longest intervals`. It returns `null` for fewer than 100 intervals. Even at 100, a single sample dominates that tail. Report the source's convention before comparing.

**Known test case** · With 99 intervals of 10 ms and one of 40 ms, the mean is 10.3 ms, the rate is 97.09 FPS, p99 is 10 ms, and the 1% low defined above is 25 FPS. Inverting p99 would yield 100 FPS and measure a different metric.
