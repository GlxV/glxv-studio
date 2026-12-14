# From package to process

The [JAR auditor](../scripts/jar_audit.py) uses Python 3.10+ and the standard library. Pass JARs from the same classpath in classpath order. The script selects the highest eligible version in `META-INF/versions` when the manifest enables multi-release support. See the [JAR specification](https://docs.oracle.com/en/java/javase/21/docs/specs/jar/jar.html) and [class file format](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-4.html).

| Symptom | How to distinguish causes |
| --- | --- |
| `UnsupportedClassVersionError` | Check the loaded file and its major version. Java 8, 11, 17, and 21 use 52, 55, 61, and 65 respectively. On modern releases, minor version 65535 requires preview features enabled on that exact release. |
| `NoSuchMethodError` | Compare the name **and descriptor** using `javap -p -s -classpath lib.jar pacote.Tipo`. Check where the class loaded from with `-Xlog:class+load=info` on JDK 9+. |
| `NoClassDefFoundError` | Also look for the first `ExceptionInInitializerError`. An earlier initialization failure can leave a class unusable even when present. |
| Missing service after shading | Check how `META-INF/services` entries were merged, name relocation, resources, the manifest, and any signatures. Validate with the same loader and module. |

The auditor reads headers and flags duplicate names. It does not resolve symbols, services, modules, signatures, nested JARs, or separate class loaders. Files without classes may contain useful resources. For `java -jar`, check `Main-Class` and the dependencies expected by the manifest or launcher. Reproduce the distribution command in an empty directory to expose reliance on resources supplied by the IDE.

## Concurrency

For a process you own or have permission to inspect, compare two or more `jcmd <pid> Thread.print -l` captures while the symptom occurs. Correlate monitor ownership, waits, queues, pools, and progress. A parked thread may be idle. In bounded pools, look for tasks waiting for child tasks queued on the same executor. Monitor deadlock and pool exhaustion have distinct signatures.

Narrow down races with barriers or latches, set a time limit, and interrupt workers at the end. For a shared increment, `volatile` provides visibility, but the read–add–write cycle still allows lost updates. Protect the entire invariant. Confirm the total and termination across multiple runs and record what sampling may have missed.

See [visibility guarantees](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/concurrent/package-summary.html) and [jcmd](https://docs.oracle.com/en/java/javase/21/docs/specs/man/jcmd.html).
