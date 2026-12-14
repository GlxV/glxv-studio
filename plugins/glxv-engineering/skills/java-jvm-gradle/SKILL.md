---
name: java-jvm-gradle
description: "Implement and troubleshoot Java builds, packaging, JDK compatibility, dependencies, or concurrency with Gradle or Maven. Use for compilation, test, runtime, and classpath failures. Skip this skill for trivial text edits in Java."
---

# Java, JVM, and Gradle

Locate the first step that diverges from expectations. When reproducing an error, record the task, the first useful cause, and the version of the artifact that actually failed. Check the origins of wrappers, plugins, and scripts before running an unfamiliar build, even offline.

- For discrepancies between the IDE, CI, and terminal, distinguish the JDK running the build, the compiler, the `--release` target, and the test or application JVM. Choose the narrowest adjustment. See [toolchains and dependencies](references/build.md).
- If tests pass but the package fails, examine the final JAR and classpath order. `python -B scripts/jar_audit.py --release 17 app.jar lib.jar` reads headers without loading classes. Exit code 1 indicates conflicts or suspicious versions and 2 indicates invalid input. See [packaging and concurrency](references/runtime.md).
- For hangs or intermittent results, look for missing synchronization or a circular wait. Preserve the concurrent scenario in the regression test.

Confirm the fix with the smallest reproduction. If the error occurs in the package, run that package on the affected JVM. Identify cached tasks, skipped tests, and versions that remain untested. A toolchain change can mask an incompatible dependency.

**Example** · “The build uses Java 21 and I need to ship for Java 17.” Check the APIs and dependencies available to the Java 17 target, compile with `--release 17`, and test the distribution on Java 17.
