---
name: performance-profiling
description: "Use profiles and traces to investigate slowdowns, stutter, latency, contention, CPU/GPU usage, memory, or I/O in Java and native programs. Use to locate bottlenecks. For statistical comparisons between versions, use benchmark-methodology."
---

# Performance Diagnostics

Define the observable symptom, execution window, and unit of measurement. Choose a short capture that includes the problem and a healthy interval. Check the tool, permissions, clock, filters, and collection overhead before assigning a cause.

- JVM with an authorized local recording → [JFR, allocation, JIT, and locks](references/jvm.md). With JDK 17+, run `java scripts/JfrDigest.java perfil.jfr` to count events and list methods at the top of sampled stacks.
- Native application, GPU, or presentation stalls → [Windows, frames, and resources](references/windows.md). Choose a trace based on the hypothesis. Avoid starting system-wide collectors by default.

Correlate the critical path with the slow interval. A busy thread may lie outside that path. Record what the tool cannot observe and which measurement distinguishes the remaining hypotheses. After any fix, repeat the workload and validate the user-facing metric with heavy collection disabled.

**Example** · “P99 frame time gets worse when loading maps.” Align pauses and reads with slow frames. If events are disabled or samples are insufficient, report the gap and choose a better capture before tuning the heap.
