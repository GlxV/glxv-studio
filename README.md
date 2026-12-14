<p align="center">
  <img src="docs/images/aurora.jpg" alt="GLXV Creative Studio — a luminous violet and magenta ribbon from the Aurora animation" width="880">
</p>

# GLXV Studio

**An adaptive engineering and creative plugin ecosystem for OpenAI Codex.**

[Install](#installation) · [Explore 33 skills](#skill-catalog) · [Watch the demos](#showcase) · [Release notes](CHANGELOG.md) · [Contribute](CONTRIBUTING.md)

GLXV Studio helps Codex choose how much work a task needs and what evidence would settle it. A one-line conversion bug can end with a focused regression test. An intermittent crash needs a reproduction. A claim about in-game performance needs measurements from the game.

| | Plugin | What you can ask it to do |
|---|---|---|
| <img src="plugins/glxv-engineering/assets/logo.png" width="52" alt=""> | **[GLXV Engineering](plugins/glxv-engineering/)** · 26 skills | Isolate a race, inspect Java bytecode, validate a Minecraft bridge, profile frame time or hand a verified checkpoint to another session. |
| <img src="plugins/glxv-creative-studio/assets/logo.png" width="52" alt=""> | **[GLXV Creative Studio](plugins/glxv-creative-studio/)** · 7 skills | Direct a sequence, build a Blender scene, draw with code, generate local captions or locate a frozen section of a video. |

## Installation

Use a Codex CLI with `plugin marketplace add` and `plugin add` available. Check with `codex plugin --help`. Choose either plugin or install both.

```sh
codex plugin marketplace add GlxV/glxv-studio --ref v1.0.0
codex plugin add glxv-engineering@glxv-studio
codex plugin add glxv-creative-studio@glxv-studio
codex plugin list --marketplace glxv-studio
```

**Open a new Codex session** after installing. Select a skill from the picker or mention its qualified name in a request. The final command lists the installed plugins. To check skill discovery, try a prompt below.

<details>
<summary>Install from a local checkout or a release archive</summary>

```sh
git clone --branch v1.0.0 --depth 1 https://github.com/GlxV/glxv-studio.git
cd glxv-studio
codex plugin marketplace add .
codex plugin add glxv-engineering@glxv-studio
codex plugin add glxv-creative-studio@glxv-studio
```

Alternatively, extract a [release package](https://github.com/GlxV/glxv-studio/releases/tag/v1.0.0) and run the marketplace command in the extracted folder containing `.agents/plugins/marketplace.json`. Install only the plugins included in that package. Choose one source for the marketplace and keep a local source folder in place.

</details>

<details>
<summary>Remove the plugins</summary>

Remove the packages you installed, then remove the marketplace if you no longer use it.

```sh
codex plugin remove glxv-engineering@glxv-studio
codex plugin remove glxv-creative-studio@glxv-studio
codex plugin marketplace remove glxv-studio
```

This leaves separately installed creative tools, models and project dependencies alone.

</details>

## Try it

```text
$glxv-engineering:systematic-debugging
Reproduce this cache failure with a controlled thread interleaving.
Verify that the fix still distinguishes a missing key from a stored null.
```

```text
$glxv-engineering:real-runtime-validation
Check the HUD on a LAN host. Report separately what was verified
on the client, on the server and only by the build.
```

```text
$glxv-creative-studio:audiovisual-qa
Scan my export for freezes and silence. Give timestamps and explain
which sections you inspected visually.
```

## Skill catalog

### GLXV Engineering

**Adaptive skill selection** starts with scope, risk, available tools and the current project state. The router provides guidance when choices overlap. Codex still controls discovery and invocation. There is no always-on hook or automatic change to a model or reasoning setting.

**Context-efficient workflows** keep the initial instructions short and link to deeper references or helpers. Selected files can be fingerprinted for a handoff. Profiling and benchmarking separate the cause of a bottleneck from a measurement of its impact.

| Workflow | Skills |
|:---|:---|
| Choose a workflow | [skill-router](plugins/glxv-engineering/skills/skill-router/SKILL.md) · [reasoning-budget](plugins/glxv-engineering/skills/reasoning-budget/SKILL.md) · [persistent-engineering](plugins/glxv-engineering/skills/persistent-engineering/SKILL.md) |
| Design and deliver | [brainstorming](plugins/glxv-engineering/skills/brainstorming/SKILL.md) · [writing-plans](plugins/glxv-engineering/skills/writing-plans/SKILL.md) · [executing-plans](plugins/glxv-engineering/skills/executing-plans/SKILL.md) · [subagent-driven-development](plugins/glxv-engineering/skills/subagent-driven-development/SKILL.md) |
| Diagnose and verify | [systematic-debugging](plugins/glxv-engineering/skills/systematic-debugging/SKILL.md) · [test-driven-development](plugins/glxv-engineering/skills/test-driven-development/SKILL.md) · [verification-before-completion](plugins/glxv-engineering/skills/verification-before-completion/SKILL.md) · [real-runtime-validation](plugins/glxv-engineering/skills/real-runtime-validation/SKILL.md) · [adversarial-review](plugins/glxv-engineering/skills/adversarial-review/SKILL.md) |
| Review and integrate | [requesting-code-review](plugins/glxv-engineering/skills/requesting-code-review/SKILL.md) · [receiving-code-review](plugins/glxv-engineering/skills/receiving-code-review/SKILL.md) · [using-git-worktrees](plugins/glxv-engineering/skills/using-git-worktrees/SKILL.md) · [finishing-a-development-branch](plugins/glxv-engineering/skills/finishing-a-development-branch/SKILL.md) |
| Profile and measure | [performance-profiling](plugins/glxv-engineering/skills/performance-profiling/SKILL.md) · [benchmark-methodology](plugins/glxv-engineering/skills/benchmark-methodology/SKILL.md) |
| Build for the JVM | [java-jvm-gradle](plugins/glxv-engineering/skills/java-jvm-gradle/SKILL.md) · [java-agent-engineering](plugins/glxv-engineering/skills/java-agent-engineering/SKILL.md) |
| Work with games and Windows | [minecraft-multiversion](plugins/glxv-engineering/skills/minecraft-multiversion/SKILL.md) · [mc-pilot](plugins/glxv-engineering/skills/mc-pilot/SKILL.md) · [unreal-engine-modding](plugins/glxv-engineering/skills/unreal-engine-modding/SKILL.md) · [windows-native-engineering](plugins/glxv-engineering/skills/windows-native-engineering/SKILL.md) |
| Communicate and resume | [fala-reta](plugins/glxv-engineering/skills/fala-reta/SKILL.md) · [context-handoff](plugins/glxv-engineering/skills/context-handoff/SKILL.md) |

### GLXV Creative Studio

**Procedural art and motion design** connect creative direction to executable examples. **Audiovisual quality assurance** combines stream inspection, full decoding and targeted review. Detection results are candidates to investigate. A black frame may be part of an intentional fade.

| Workflow | Skills |
|:---|:---|
| Direct the piece | [creative-direction](plugins/glxv-creative-studio/skills/creative-direction/SKILL.md) · [motion-design](plugins/glxv-creative-studio/skills/motion-design/SKILL.md) |
| Construct the scene | [procedural-art](plugins/glxv-creative-studio/skills/procedural-art/SKILL.md) · [blender-procedural](plugins/glxv-creative-studio/skills/blender-procedural/SKILL.md) |
| Finish and inspect | [ffmpeg-engineering](plugins/glxv-creative-studio/skills/ffmpeg-engineering/SKILL.md) · [local-transcription](plugins/glxv-creative-studio/skills/local-transcription/SKILL.md) · [audiovisual-qa](plugins/glxv-creative-studio/skills/audiovisual-qa/SKILL.md) |

## Showcase

### Aurora · One scene, two renderers

[![Six frames of the Aurora ident](docs/images/sequence.jpg)](examples/motion/)

[Watch Remotion ↗](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Aurora-Remotion.mp4) · [Watch HyperFrames ↗](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Aurora-HyperFrames.mp4) · [Explore both adapters](examples/motion/)

Two independent adapters rendered the same seven-second composition at 1920 × 1080 and 30 fps. The 210 decoded frames matched in this example. Both adapters share the scene and soundtrack. This checks the timing of this composition, without establishing general equivalence between the engines.

| Tsukimi · Blender | Two Currents · Drawing with code |
|:---:|:---:|
| [![Procedural moon garden with a bridge and a cherry tree](docs/images/tsukimi.jpg)](plugins/glxv-creative-studio/skills/blender-procedural/scripts/moongarden.py) | [![Eight stages of the construction of two koi](docs/images/koi.png)](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Two-Currents.mp4) |
| A procedural miniature. The exported GLB was reimported with 14 mesh objects and 27 materials. [Scene source](plugins/glxv-creative-studio/skills/blender-procedural/scripts/moongarden.py) | The time-lapse follows actual drawing operations across 725 frames. [Watch the process](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Two-Currents.mp4) · [Drawing source](plugins/glxv-creative-studio/skills/procedural-art/scripts/koi.py) |

## Requirements

The marketplace contains skills and helpers. Installing it does not install the following runtimes. Use only what your task needs.

| Workflow | Tested setup or prerequisite |
|---|---|
| Codex | Windows x64. Local discovery was checked with CLI 0.172.0 and Desktop runtime 0.177.4. Other platforms and versions remain unverified. |
| Engineering helpers | Python 3.13 was used for the examples. The optional structure validator requires PyYAML. The visual comparison helper uses Node.js. |
| Java, Minecraft and Windows | The JVM lab used JDK 17 and 21, Gradle 9.7.1 and JFR. MC Pilot requires a compatible `mct` installation and an authorized test environment. Native debugging tools depend on the target application. |
| Remotion and HyperFrames | Separate optional [React](examples/motion/remotion/) and [HTML](examples/motion/hyperframes/) examples. Tested with Remotion 4.0.549, HyperFrames Producer 0.10.43, Node 26.4 and Chrome Headless Shell. The Remotion example pins a Windows x64 dependency. |
| 3D and drawing | Blender 4.5.9 LTS with bundled Python. The vector drawing example uses PySide6 and NumPy. |
| Media and transcription | FFmpeg and FFprobe 8.1 on PATH. Faster Whisper 1.2.1 with local multilingual Base weights on CPU. The sample used clean, synthetic Portuguese speech. |

[Example setup and commands](docs/examples.md) · [Codex plugin documentation](https://developers.openai.com/codex/plugins/build)

## How this relates to Superpowers

GLXV Engineering adapts eleven workflows from [Superpowers](https://github.com/obra/superpowers) and local variants. It adds guidance for specialized runtimes, performance measurements and handoff. The creative plugin is independent of those engineering workflows.

A small comparison supplied one guide at a time to the same configured model. Both sets of instructions led to the correct unit conversion and diagnosed the cache race. In the HUD case, Superpowers initially drew a clearer distinction between supporting each loader separately and testing interoperability. We revised the GLXV guidance and repeated that case.

Each condition was sampled once. The exercise compared written guidance on self-contained prompts without tool calls. It does not establish general superiority, automatic routing quality or guaranteed token savings.

## Limits and contribution

- Most skill bodies and supporting references are in Brazilian Portuguese. This project guide and its examples are in English.
- A test on one JDK, loader or device covers that environment. The original Minecraft client was offline, so no in-game compatibility or FPS result is claimed.
- Runtime validation depends on the tools, permissions and data available to the session. The visual review of the videos used sampled frames.
- Existing workflow packs can overlap with these skills. Use a separate profile to compare them. Installation does not disable your current skills.

[Contribution guide](CONTRIBUTING.md) · [MIT license](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)

Thanks to Jesse Vincent and the Superpowers project, MC Pilot contributors and LottieFiles. GLXV Studio is an independent community project.
