# Entry points, visibility, and lifecycle

For startup, check `Premain-Class` in the main section of the manifest and look for `public static void premain(String, Instrumentation)` or its single-argument form. `Agent-Class` specifies the dynamic entry point. An uncaught exception during `premain` can abort the JVM. A transformer failure can leave the application running unchanged.

The [manifest reader](../scripts/agent_manifest.py) checks the name, duplicate attributes, line continuations, and the presence and magic number of the base class in the JAR itself. It rejects ambiguous headers and manifests larger than 1 MiB. Inspect packages that rely on an external or versioned-only entry point separately. The reader cannot establish signature validity, method availability, dependency completeness, overall integrity, or trustworthiness.

```powershell
& "$jdk/bin/javap.exe" -classpath probe.jar -p -s glxv.probe.DemoAgent
& "$jdk/bin/java.exe" -Xverify:all -javaagent:probe.jar=demo -cp "demo.jar;asm-9.9.jar" glxv.demo.Demo smoke
```

The second command assumes the verified demo JARs are in the current directory. On Windows, the quotes preserve the classpath separator. If a path contains spaces, pass the entire option as one argument, for example `"-javaagent:$probe=demo"`.

## Class loaders

Class identity includes the defining loader. Narrow the target by internal name, loader, module when necessary, and expected origin. Treat `loader == null` as the bootstrap loader. Avoid loading the class being transformed or recursively resolving dependencies through reflection or logging in the callback. Inserted code resolves symbols in the context of the transformed class. A helper visible to the agent may be invisible to the target.

For `LinkageError`, record the first cause, origins, and loaders on both sides. Investigate incompatible ASM versions, missing descriptors, duplicate packages, and cross-module access. Isolate dependencies when necessary and respect licenses. Avoid opening modules in bulk to mask an incompatibility.

## Only if the class is already loaded

Consider a controlled restart before modifying a live JVM. For retransformation, check `Can-Retransform-Classes`, `isRetransformClassesSupported()`, and `isModifiableClass(type)`. A transformer that needs to run again must have been registered with the appropriate capability. The JVM reuses the previous output of transformers that lack retransformation support. The input may have a reordered constant pool and already include changes from other agents.

Maintain structural compatibility during retransformation. Do not add or remove members or change signatures or the class hierarchy. Test two passes and check for duplicate probes. Active frames may finish running the previous code. `removeTransformer` unregisters the transformer for future calls, subject to in-flight callbacks, and leaves installed bytecode in place. Plan an authorized restoration or restart and check the output after rollback.

Sources · [java.lang.instrument package](https://docs.oracle.com/en/java/javase/21/docs/api/java.instrument/java/lang/instrument/package-summary.html), [Instrumentation](https://docs.oracle.com/en/java/javase/21/docs/api/java.instrument/java/lang/instrument/Instrumentation.html), and [ClassFileTransformer](https://docs.oracle.com/en/java/javase/21/docs/api/java.instrument/java/lang/instrument/ClassFileTransformer.html).
