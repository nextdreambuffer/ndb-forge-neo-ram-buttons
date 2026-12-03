# Forge RAM Buttons — CHANGELOG

本文件記錄 Forge RAM Buttons 的版本歷史。

## 1.0.0 — 2026-12-03 (current)

### Added
- **🧹 Free VRAM** — `backend.memory_management.unload_all_models()` + `soft_empty_cache(True)`;
  offloads the active models off the GPU and clears the CUDA cache. The checkpoint
  cache is kept, so the next Generate reloads fast.
- **🆒 Purge RAM** — `modules.sd_models.unload_model_weights()` + `gc.collect()`;
  also drops the checkpoint cache from system RAM (DDR) and runs the garbage collector.
- Both buttons are inserted natively (Python block tree) **immediately left of the
  checkpoint Reload button, on the same line**, in the **txt2img** and **img2img** tabs,
  right-aligned and sized to match the host's small tool buttons.
- English hover tooltips via `javascript/ram_buttons.js`.
- No extra dependencies — uses only Forge's bundled stack (`gradio`, `memory_management`,
  `sd_models`, `psutil`).

### Fixed / Removed
- None (initial release).
