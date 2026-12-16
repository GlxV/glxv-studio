[English](https://github.com/GlxV/glxv-studio/tree/en) · [Português (Brasil)](https://github.com/GlxV/glxv-studio/tree/pt-br)

<img src="docs/images/banner.png" alt="GLXV Studio — Engineering / Creative Studio" width="100%">

# GLXV Studio

**An adaptive engineering and creative plugin ecosystem for OpenAI Codex.**

[Install](#installation) · [Demos](#aurora) · [33 skills](docs/skills.md) · [Examples](docs/examples.md) · [Release notes](CHANGELOG.md) · [Contribute](CONTRIBUTING.md)

### <img src="plugins/glxv-engineering/assets/logo.png" width="36" alt=""> [GLXV Engineering](plugins/glxv-engineering/) · 26 skills

Isolate a race, inspect Java bytecode, validate a Minecraft bridge, profile frame time or hand a verified checkpoint to another session.

### <img src="plugins/glxv-creative-studio/assets/logo.png" width="36" alt=""> [GLXV Creative Studio](plugins/glxv-creative-studio/) · 7 skills

Direct a sequence, build a Blender scene, draw with code, generate local captions or locate a frozen section of a video.

<details>
<summary>Working principles</summary>

- **Adaptive** — Start with the smallest check that could change a decision.
- **Verifiable** — Distinguish a successful build from behavior observed in the game.
- **Extensible** — Pick one plugin or both. Load specialist references on demand.

</details>

<a id="aurora"></a>

## Aurora · One scene, two renderers

[![Six frames of the Aurora ident](docs/images/sequence.jpg)](examples/motion/)

[Animation still](docs/images/aurora.jpg) · [Watch Remotion ↗](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Aurora-Remotion.mp4) · [Watch HyperFrames ↗](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Aurora-HyperFrames.mp4) · [Explore both adapters](examples/motion/)

Two independent adapters rendered the same seven-second composition at 1920 × 1080 and 30 fps. The 210 decoded frames matched in this example. Both adapters share the scene and soundtrack. This checks the timing of this composition, without establishing general equivalence between the engines.

| Tsukimi · Blender | Two Currents · Drawing with code |
|:---:|:---:|
| [![Procedural moon garden with a bridge and a cherry tree](docs/images/tsukimi.jpg)](plugins/glxv-creative-studio/skills/blender-procedural/scripts/moongarden.py) | [![Eight stages of the construction of two koi](docs/images/koi.png)](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Two-Currents.mp4) |
| A procedural miniature. The exported GLB was reimported with 14 mesh objects and 27 materials. [Scene source](plugins/glxv-creative-studio/skills/blender-procedural/scripts/moongarden.py) | The time-lapse follows actual drawing operations across 725 frames. [Watch the process](https://github.com/GlxV/glxv-studio/releases/download/v1.0.0/Two-Currents.mp4) · [Drawing source](plugins/glxv-creative-studio/skills/procedural-art/scripts/koi.py) |

## Installation

With repository access and a Codex CLI supporting `codex plugin --help`, download [English](https://github.com/GlxV/glxv-studio/releases/download/v1.1.0/glxv-studio-1.1.0-en.zip) or [Brazilian Portuguese](https://github.com/GlxV/glxv-studio/releases/download/v1.1.0/glxv-studio-1.1.0-pt-br.zip). Extract one archive into a short, permanent folder. Run these commands there, next to `.agents/`. Keep only the **plugin add** lines you want.

```sh
codex plugin marketplace add .
codex plugin add glxv-engineering@glxv-studio
codex plugin add glxv-creative-studio@glxv-studio
codex plugin list --marketplace glxv-studio
```

**Open a fresh session.** Alternatively, clone `en` or `pt-br` and run the same commands in the checkout. Keep the source folder. Both editions share IDs. Use one per profile. To switch, remove the installed GLXV plugins and marketplace first.

<details><summary>Uninstall</summary>

```sh
codex plugin remove glxv-engineering@glxv-studio
codex plugin remove glxv-creative-studio@glxv-studio
codex plugin marketplace remove glxv-studio
```

</details>

## Try it

The user's language guides replies in either edition. Codex controls [skill discovery](https://developers.openai.com/codex/skills). Mention a skill to make the choice explicit. The router offers guidance when tasks overlap. It cannot intercept prompts, force a workflow or change model settings.

```text
$glxv-engineering:systematic-debugging
Force eviction between the two cache reads. Test stored nulls too.
```

```text
$glxv-creative-studio:audiovisual-qa
Find freezes and silence in the export. Which frames did you inspect?
```

## Already using Superpowers?

Try GLXV for a Minecraft loader matrix, native Windows debugging, reproducible benchmarks or a creative handoff. Short entry points link to deeper references to keep context focused. Eleven engineering workflows adapt [Superpowers](https://github.com/obra/superpowers). Compare overlapping packs in separate profiles.

Both guides solved the conversion and cache tasks in a small comparison. Superpowers initially distinguished loader support from interoperability more clearly on the HUD task. We revised GLXV and repeated that case. One sample per condition, the same configured model and no tools. This exercise cannot establish superiority, routing quality or token savings.

[Updated comparison](docs/verification.md) · The second round covered the HUD and data replication. The revision restored performance controls while keeping individual support separate from interoperability.

## Requirements

Codex discovery was checked on Windows x64 with CLI 0.172.0 and Desktop runtime 0.177.4. Linux CI covers structure and offline tests only. Codex on Linux and macOS remains unverified. On Windows, use short paths for checkout, extraction and build output. Some tools still enforce [path limits](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation).

Optional tools are separate. The examples used Python 3.13, JDK 17/21 and Gradle 9.7.1, Blender 4.5.9 LTS, PySide6, NumPy, FFmpeg/FFprobe 8.1 and Faster Whisper 1.2.1 with local Base weights on clean synthetic Portuguese speech. The Remotion example pins Windows x64 esbuild. See [example setup](docs/examples.md). Video review sampled frames. MC Pilot requires a compatible `mct` and an authorized client. The original client was offline. No gameplay or FPS result is claimed.

[Contribute](CONTRIBUTING.md) · [MIT](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)

Independent community project. Thanks to Jesse Vincent, Superpowers, MC Pilot contributors and LottieFiles.
