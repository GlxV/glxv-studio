# Targeted JFR recording

Prefer an existing recording. For your own demo, use a JDK compatible with the application and a private working directory with an unused output filename. The example records until the application exits or the duration expires, with a size limit. Check the parameters for the version in use.

```powershell
$recording = '-XX:StartFlightRecording=filename=perfil.jfr,settings=profile,dumponexit=true,duration=30s,maxsize=64m,jdk.InitialEnvironmentVariable#enabled=false,jdk.InitialSystemProperty#enabled=false,jdk.SystemProcess#enabled=false'
& "$jdk/bin/java.exe" $recording -jar demo.jar profile
& "$jdk/bin/jfr.exe" summary perfil.jfr
& "$jdk/bin/java.exe" "$skill/scripts/JfrDigest.java" perfil.jfr glxv.Batch
```

`$skill` is this skill's directory. The final argument to the [reader](../scripts/JfrDigest.java) specifies an additional event type to count. The reader processes `RecordingFile` sequentially, lists up to eight methods by how often they appear at the top of `jdk.ExecutionSample` stacks, and reports samples without stacks separately. For a running process, confirm its identity and your authorization and consult `jcmd <pid> help JFR.start`. Avoid exposing arguments, paths, and raw recordings. Even with the filters above, the recording may contain private data.

## Distinguish competing hypotheses

| Evidence | Question or check |
| --- | --- |
| Many samples in one method | Is the thread on the critical path during the slow window? Distinguish self and inclusive samples, native code, and waiting time. |
| Heap or RSS growth | Does the live set grow after comparable GC cycles? Compare allocation rate, retention, and native memory. `ObjectAllocationSample` counts do not measure bytes. Examine weights, type, and stack when available. |
| `GCPhasePause` | Compare pause timing and duration with spikes. Avoid adding nested phases or counting all concurrent GC time as pauses. |
| `JavaMonitorEnter`, `ThreadPark`, I/O | Check duration, thread, lock owner, and the completion event that ends the wait. Distinguish queuing, slow reads, and normal idleness. |
| JIT and warmup | Correlate `Compilation` and `Deoptimization` with the initial segment and repeat with the steady phase isolated. |

Check time coverage, frequency, thresholds, `DataLoss`, and stack availability. Zero events may reflect filtering, missing support, a short window, or a genuine absence of events. JFR does not measure GPU time directly. For native, CPU, or wall-clock samples, check [async-profiler](https://github.com/async-profiler/async-profiler) support on the available platform. [VisualVM](https://visualvm.github.io/) can help inspect threads and the heap. Snapshots and heap dumps can cause pauses and contain sensitive data.

Sources · [java and JFR](https://docs.oracle.com/en/java/javase/21/docs/specs/man/java.html), [jfr](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jfr.html), [RecordingFile](https://docs.oracle.com/en/java/javase/21/docs/api/jdk.jfr/jdk/jfr/consumer/RecordingFile.html), and [jcmd](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html).
