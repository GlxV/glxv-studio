---
name: java-agent-engineering
description: "Build, review, and validate authorized Java agents with Instrumentation, ASM, and transformers. Use for premain, retransformation, class loaders, VerifyError, LinkageError, or instrumentation overhead. For ordinary dependency issues without transformation, use Java build diagnostics."
---

# Java Instrumentation

Identify the authorized application, loader, JDK version, and observable effect. Prefer a disposable JVM started with `-javaagent` for development and reproduction. Never assume permission to attach to another process.

- **Startup.** With Python 3.10+, `python -B scripts/agent_manifest.py probe.jar --expect glxv.probe.DemoAgent` inspects the JAR without executing it. Check the entry point, requested capabilities, and dependency origins using [loading and retransformation](references/lifecycle.md).
- **Class transformation.** Filter before parsing bytes. Match the exact internal name, method, and descriptor. Return `null` for a mismatch. See [ASM, verification, and overhead](references/bytecode.md) for frame changes, verification issues, or regressions.
- **Acceptance.** Run a control without the agent, then run with the probe disabled and enabled. Compare functional output and an independently observable effect of the probe. Test a similar class or overload that should remain untouched. Record versions, flags, and results for each JVM.

**Example** · When counting calls to `mix(long,int)` in the demo, require three observations and the same checksum as the control. Correct output with zero observations may indicate a silent transformer failure. To undo the test, stop the demo JVM and start a new one without the agent.
