# Privacy
隱私聲明

RAM Buttons is a **local-only** extension. It makes **no network requests**, downloads
**nothing**, reads **no files**, and stores **nothing** on disk. It simply calls Forge's
own memory-management functions to hand GPU VRAM / system RAM back — **without restarting**.

RAM Buttons 是一款**純本機**擴充功能。它**不發出任何網路請求**、**不下載任何東西**、
**不讀取任何檔案**、也**不儲存任何東西**到磁碟。它只是呼叫 Forge 自家的記憶體管理函式，
把 GPU VRAM／系統 RAM 放回來——**不用重啟**。

## What it does
它做什麼

- **🧹 Free VRAM** calls `backend.memory_management.unload_all_models()` + `soft_empty_cache(True)` —
  offloads the active models off the GPU and clears the CUDA cache.
  呼叫 `backend.memory_management.unload_all_models()` + `soft_empty_cache(True)`——
  把目前的 model 移出 GPU 並清除 CUDA 快取。
- **🆒 Purge RAM** calls `modules.sd_models.unload_model_weights()` + `gc.collect()` —
  also drops the checkpoint cache and runs the garbage collector.
  呼叫 `modules.sd_models.unload_model_weights()` + `gc.collect()`——
  連 checkpoint cache 一起丟掉並跑垃圾回收。

## Local reads
本機讀取

- Reads **no files** and **no settings**. It calls only Forge's in-memory APIs.
  **不讀取任何檔案**、**不讀取任何設定**。它只呼叫 Forge 的記憶體中 API。
- The browser script (`javascript/ram_buttons.js`) only sets a **`title`** (hover tooltip)
  on the two buttons. It reads **nothing** — no `localStorage`, no cookies, no clipboard.
  瀏覽器腳本（`javascript/ram_buttons.js`）只為兩顆按鈕設定 **`title`**（hover 提示）。
  它**不讀取任何東西**——不碰 `localStorage`、cookie、剪貼簿。

## Local writes
本機寫入

- **None.** It writes no files, keeps no logs of its own, and stores no state.
  **無。**不寫任何檔案、不自建日誌、不儲存任何狀態。

## External communication
對外連線

- **None.** RAM Buttons makes **zero** network calls and connects to **no** external service.
  It is **fully offline**.
  **無。**RAM Buttons **不發出任何**網路請求、**不連線**任何外部服務。它**完全離線**。

## Permissions & risks
權限與風險

- No browser permissions required.
  不需要任何瀏覽器權限。
- The buttons run on the web-server thread (`queue=False`); the worst case is a model
  reload, which cannot corrupt a generation or a checkpoint.
  按鈕走 web-server thread（`queue=False`）；最壞情況就是重新載入 model，
  不會弄壞任何生成結果或 checkpoint。

## License & responsibility
授權與責任

- This extension is licensed under the **MIT License** (see `LICENSE`); keep this license
  and credit the author.
  本擴充採用 **MIT 授權**（詳見 `LICENSE`）；須保留本授權並標註作者。
- Provided **as-is**, without warranty of any kind.
  依**現況（as-is）**提供，不附任何形式的擔保。
