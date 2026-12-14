# Match the experimental design to the question

Choose a primary metric, specify which direction indicates improvement, and define a scenario and a criterion for functional equivalence. Distinguish startup time, single-operation latency, throughput under load, and frame pacing. For service latency, record concurrency, offered request rate, queues, errors, and timeouts. A client that waits for each response before sending the next request can hide stalls that occur under constant load.

## A/B comparison

1. Record the build or hash, hardware, OS, runtime and driver versions, flags, power, temperature if observable, concurrent load, input, and seed. Hold controllable factors constant. Document cold or warm cache state and discard changes that violate equivalence.
2. Run a pilot. Inspect the time series to choose a useful warmup window and run duration. For cold starts, preserve cold conditions and measure each attempt in a fresh process. Keep heavy profiling in a separate run.
3. Set a repetition budget or precision target before comparing. Interleave AB and BA pairs or randomize the order reproducibly. Avoid measuring all A runs before B runs. Use the same input within each pair. Repeat in blocks if temperatures drift.
4. Calculate one estimate per run. For time, `100 × (A − B) / A` gives the percentage reduction for positive A. For throughput, use `100 × (B − A) / A`. Report paired differences, median, and spread. With enough independent repetitions, estimate an interval by resampling whole pairs. Report the method, seed, and sample size. Many frames from one session still represent a single independent session.
5. If variability or a confounding factor prevents you from distinguishing the effect from noise, classify the result as inconclusive. Avoid picking the best run. A change in functional correctness invalidates the performance comparison.

## JVM

For microbenchmarks that guide decisions, consider an isolated [JMH](https://github.com/openjdk/jmh) project with explicit annotation processing, parameters, forks, warmup iterations, and measurement iterations. Prevent the compiler from eliminating or precomputing the work. Return or consume the result, vary the input while excluding setup time, and inspect generated code if the result seems impossible. [Separate forks](https://github.com/openjdk/jmh/blob/master/jmh-samples/src/main/java/org/openjdk/jmh/samples/JMHSample_12_Forking.java) help isolate optimization profiles.

An offline demo can time long batches with `System.nanoTime()`, verified output, and a fresh JVM per run. Record duration, operations per batch, and GC and heap flags. Dividing by batch size gives the average amortized cost for that sequence. Do not infer the distribution of individual latencies or the speed of the entire application.
