# Bytecode verification and overhead

| Failure | Evidence to collect next |
| --- | --- |
| The agent started but nothing changed | Confirm that the target loaded after registration. Check its internal name, such as `glxv/demo/Workload`, its loader, origin, and descriptor `(JI)J`. Count matches and skips without printing method data. |
| ASM rejects the major version | Check which library version actually loaded and its [class file support](https://asm.ow2.io/versions.html). The visitor API version and the class file version serve different purposes. |
| `VerifyError` | Locate the offset, compare `javap -c -p -v` output before and after transformation, and reconstruct the stack, local variable types, and jump targets. Check exceptional paths, double-slot values, and uses of `this` before initialization in constructors. |
| The class loads but invocation fails | Check helper access and resolution in the actual loader, including static initialization, modules, and the descriptor. Execute the transformed branch. |

Never modify the array supplied by the JVM. A static `()V` call inserted at the start of an ordinary method without adding branches may preserve the stack size and frames. If you introduce a branch or handler or change local variables, recompute the affected values. `COMPUTE_MAXS` does not recompute frames. With `COMPUTE_FRAMES`, ensure safe resolution of the common superclass in the target context without defining the class being transformed. The visitor must preserve runtime-compatible attributes and class file version.

When available, use `CheckClassAdapter` with compatible ASM dependencies and the full classpath. Also test with `-Xverify:all` and actual class loading and invocation. Cover normal return, an exception, and an unrelated target. If instrumentation observes errors, preserve the original exception. Avoid retaining strong references to classes and loaders across reloads.

Separate startup and transformation time from recurring overhead. Compare the same workload in fresh JVMs, alternating runs with and without collection. Check allocations per event, counter contention, event loss, JIT effects, and growth after reloads. A counting test cannot quantify overhead.

See the [ASM FAQ](https://asm.ow2.io/faq.html) and [class file format and verification](https://docs.oracle.com/javase/specs/jvms/se21/html/jvms-4.html).
