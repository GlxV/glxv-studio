# Identify the JVM and resolved dependency graph

Choose commands based on the project files. The examples use PowerShell and previously reviewed wrappers. Verify the distribution target and checksum, wrapper JAR, startup scripts, plugins, processors, and repositories. Even listing tasks can configure and execute code. For an experimental project, isolate working directories and caches to avoid changing the host system.

```powershell
Get-Command java,javac -All | Select-Object Name,Source
& "$env:JAVA_HOME/bin/java.exe" -version
.\gradlew.bat --version
.\gradlew.bat -q javaToolchains
.\gradlew.bat :app:dependencyInsight --dependency guava --configuration runtimeClasspath
.\gradlew.bat :app:test --tests '*ParserTest' --rerun-tasks --stacktrace
```

Compare the executable path with the daemon's JVM, the JDK configured in the IDE, `org.gradle.java.home`, and the project toolchains. A JRE may include `java` without `javac`. The daemon JVM must support the Gradle version and plugins. Check the [Gradle compatibility matrix](https://docs.gradle.org/current/userguide/compatibility.html) for the version in use. Changing the compiler target cannot fix a plugin that fails to initialize.

This Groovy DSL example compiles with JDK 21 and runs tests on Java 17.

```groovy
java { toolchain.languageVersion = JavaLanguageVersion.of(21) }
tasks.withType(JavaCompile).configureEach { options.release = 17 }
tasks.withType(Test).configureEach {
    javaLauncher = javaToolchains.launcherFor { languageVersion = JavaLanguageVersion.of(17) }
}
```

Confirm that the test JVM was found and that automatic JDK resolution is acceptable. `--release` limits the language level, class file format, and available platform APIs. Third-party dependencies, agents, and processors have their own requirements.

For Maven, compare `.\mvnw.cmd -v`, the JDK selected by [toolchains](https://maven.apache.org/guides/mini/guide-using-toolchains.html), `maven.compiler.release`, and the Surefire/Failsafe JVM. Use `.\mvnw.cmd dependency:tree -Dscope=runtime` to identify the resolved dependency. Inspect the effective POM only when necessary and filter out private data. `verify` includes earlier phases, but integration test execution depends on the configured goals.

## When versions look correct

- Compare `compileClasspath`, `runtimeClasspath`, and `testRuntimeClasspath` in the affected subproject. Check the variant, BOM constraint, transitive resolution, exclusions, and version overrides. Inspect the dedicated configuration for annotation processors.
- Check test discovery, engine, launcher, and the executed test count in the XML. `NO-SOURCE`, `UP-TO-DATE`, `FROM-CACHE`, and empty suites provide no evidence of a fresh run. If dependencies are missing offline, record their coordinates and the permitted repository. Preserve other projects' caches.
- For reproducibility, pin the distribution and dependencies with verified hashes, control encoding and generated inputs, sort files, and eliminate variable timestamps. Compare SHA-256 hashes from two builds in clean root directories. If they differ, compare ZIP entries, the manifest, and generated data before assigning a cause.

Useful sources · [Toolchains](https://docs.gradle.org/current/userguide/toolchains.html), [dependency graph](https://docs.gradle.org/current/userguide/viewing_debugging_dependencies.html), [JVM testing](https://docs.gradle.org/current/userguide/java_testing.html), and [javac](https://docs.oracle.com/en/java/javase/21/docs/specs/man/javac.html).
