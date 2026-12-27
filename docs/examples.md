# Running the examples

All commands assume a fresh checkout and a terminal in its root. Review the relevant source and manifests before running anything. The example dependencies are optional and separate from Codex plugin installation.

## Cache expiry

Run `python -B -m unittest discover -s examples/cache -v`. The [reader](../examples/cache/cache_case.py) uses one lookup and a private sentinel so a stored None remains distinguishable from an expired key. The tests force eviction before and after the lookup. The .before file holds the deliberately faulty version.

## JVM lab

The [runner](../examples/jvm/run.py) expects a full JDK, a Gradle distribution and the eight JARs listed in [dependencies.sha256](../examples/jvm/dependencies.sha256) in a Gradle cache or a flat directory. It verifies the hashes before using them. Supply those dependencies separately. The original smoke tests used Gradle 9.7.1 and JDKs 21 and 17. For example, in PowerShell with the three environment variables set to directories:

```powershell
python examples/jvm/run.py --jdk "$env:JAVA_HOME" --gradle "$env:GRADLE_HOME" --deps "$env:GLXV_JARS" --smoke-only
```

Remove `--smoke-only` for the synthetic benchmark and profiling stages. Results belong to that workload and host. They cannot establish in-game performance.

## Aurora

The Aurora example pins Remotion 4.0.551 and HyperFrames Producer 0.10.79. Their npm versions are independent of the optional Codex plugins.

[Remotion](../examples/motion/remotion/) uses a React composition. [HyperFrames](../examples/motion/hyperframes/) uses a browser seek event. Each adapter renders the same [procedural scene](../examples/motion/common/scene.mjs) on its own timeline. FFmpeg encodes the frames with an [original synthesized soundtrack](../examples/motion/common/sound.mjs).

The example locks were exercised with Node 26.4, npm 12, Windows x64, Chrome Headless Shell 158 with WebGL 2, and FFmpeg 8.1. The Remotion example explicitly pins the Windows x64 esbuild package. For other systems, review the platform dependencies before attempting to run it. Set `GLXV_CHROME` to an existing Chrome Headless Shell executable. Keep the common directory next to the two projects and retain examples/locale.txt. Run either block independently from the repository root.

```sh
cd examples/motion/remotion
npm ci --ignore-scripts --omit=optional --no-audit --no-fund
node render.mjs
```

```sh
cd examples/motion/hyperframes
npm ci --ignore-scripts --no-audit --no-fund
node render.mjs
```

Use a clean example folder because npm ci replaces its dependency tree. Allow at least 1 GB per take for temporary frames. Each adapter creates a separate directory under build. The optional [Remotion](https://github.com/openai/plugins/tree/main/plugins/remotion) and [HyperFrames](https://github.com/openai/plugins/tree/main/plugins/hyperframes) Codex plugins provide additional authoring guidance.

## Local creative tools

- [Blender scene and export](../plugins/glxv-creative-studio/skills/blender-procedural/SKILL.md) uses the Python bundled with Blender. The example locates blender on PATH. You can supply another verified executable instead.
- [Two Currents](../plugins/glxv-creative-studio/skills/procedural-art/SKILL.md) uses Python with PySide6 and NumPy. FFmpeg assembles the drawing sequence.
- [Transcription](../plugins/glxv-creative-studio/skills/local-transcription/SKILL.md) requires a Python environment with Faster Whisper and local CTranslate2 model files. The [pinned hashes](../plugins/glxv-creative-studio/skills/local-transcription/references/requirements-win-py313.txt) describe the tested Windows CPython 3.13 wheels. Activate the environment first. Use the existing model cache or pass a trusted snapshot with `--model-dir`. The helper runs offline and does not download weights.
- [Media QA](../plugins/glxv-creative-studio/skills/audiovisual-qa/scripts/scan.py) accepts a local file. Run `python plugins/glxv-creative-studio/skills/audiovisual-qa/scripts/scan.py clip.mp4`. Verify candidate events against the actual cut, especially intentional fades and holds.
