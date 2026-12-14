---
name: windows-native-engineering
description: "Diagnose crashes, ABI, DLL resolution, concurrency and packaging in Win32, C++, Rust or Tauri."
---

# Native Windows engineering

Pin the build, process architecture, Windows version, modules and matching symbols. Separate DLL resolution, ABI mismatches and runtime defects. Capture GetLastError immediately after a failure when the API documents it. Preserve the original HRESULT or NTSTATUS.

Reduce the issue to your own program or an authorized test copy. Trace ownership and lifetime of pointers, handles and callbacks through cancellation and shutdown. Exercise the installed package outside the build environment. Dumps can contain private data. Keep only what is needed locally.

[Native boundary diagnosis](references/field.md)

**Example** — Investigate an exit crash in a packaged Tauri app with its own DLL.
