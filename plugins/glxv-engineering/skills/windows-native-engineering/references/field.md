# Native boundary diagnosis

- Loader. Check the mapped module path, version, transitive dependencies and bitness with `dumpbin /headers` and `dumpbin /dependents` where available. Check signature and origin. Avoid changing global PATH or downloading standalone DLLs.
- ABI. Check alignment, calling convention, UTF-16, byte vs character counts and which allocator releases the memory. Keep exceptions and panic inside the language boundary. Use a C-compatible Rust representation and retain async buffers.
- Crash. With an authorized dump, correlate exception code, stack and module with matching build PDBs. In WinDbg inspect `!analyze -v`, `.ecxr` and `k` as applicable. The faulting frame may be a victim of earlier corruption. Reproduce under memory diagnostics in a disposable build.
- UI and Tauri. Check window thread dispatch, WebView2, command permissions and worker cancellation. Open, cancel, reopen and exit. Count threads and handles after idle.
- Packaging. Check standard privileges, spaces, accents, C++ runtime, mixed DPI and removal in a disposable profile.

## Exit crash experiment

A successful run in the IDE may load a different DLL. Use `lmvm module` in WinDbg to verify the actual module and symbol status before interpreting a stack. If a minidump lacks heap data, mark that question unresolved. Never post a raw dump publicly.

For a callback racing shutdown, record registration, cancellation, last callback, worker completion and release with monotonic timestamps. Force close while a worker is pending and compare against idle close. An event after release suggests a lifetime violation. Drain pending work before freeing its context, taking care not to wait on the UI thread for a callback that requires that thread. Retest both orders with a timeout.

[WinDbg](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/analyzing-a-user-mode-dump-file) · [GetLastError](https://learn.microsoft.com/en-us/windows/win32/debug/retrieving-the-last-error-code) · [Rust FFI](https://doc.rust-lang.org/nomicon/ffi.html)
