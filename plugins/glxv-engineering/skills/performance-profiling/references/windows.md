# CPU, GPU, memory, and presentation on Windows

Distinguish frame production rate, on-screen presentation, and input latency. Record the scene, resolution, window mode, dynamic resolution, frame limiter, VSync/VRR, frame generation, driver, power mode, and background capture. To correlate traces, use a common marker and convert clock domains and units. Avoid aligning traces by row number alone.

## Choose the instrument

- **PresentMon** · If available, check the version and help, then select the correct process and swap chain. Inspect the [CSV schema](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md). `MsBetweenPresents` measures the interval between Present calls. `DisplayedTime` describes actual time on screen and may contain `NA`. Count and explain dropped and generated frames. Never convert missing values to zero. A spike in this CSV alone cannot identify the cause.
- **Windows Performance Recorder and Analyzer** · For native CPU analysis, select sampled CPU data and symbols matching the build. For waits, inspect scheduling and thread ready time. For I/O, compare operation start times, queuing, and duration with page faults. Capture only the necessary providers. Check existing sessions before starting or stopping ETW traces and never stop someone else's sessions.
- **GPU and VRAM** · Where supported, use the GPU timeline, queues, and application markers. Consult NVIDIA Nsight Systems for synchronization and Nsight Graphics for a supported graphics frame. Compare per-engine load, GPU time, copies, budget, residency, and evictions. High VRAM allocation, overall GPU utilization, or committed RAM alone cannot establish saturation or a leak.

**Short experiment** · Keep the same route and reduce only the internal resolution. A simultaneous drop in GPU time and frame interval supports the rendering cost hypothesis. If neither changes, check the frame limiter, presentation waits, and main thread. A VSync cap can hide the difference. Record warmup and shader compilation as well.

If permissions, symbols, or hardware support are missing, limit conclusions to measured signals. Avoid installations, privilege elevation, or driver changes solely to complete a capture.

Sources · [Windows Performance Toolkit](https://learn.microsoft.com/en-us/windows-hardware/test/wpt/), [PresentMon](https://github.com/GameTechDev/PresentMon), and [Nsight Systems](https://docs.nvidia.com/nsight-systems/UserGuide/index.html).
