<a id="en-top" name="en-top"></a>

# Forge RAM Buttons

**Language**: 🇬🇧 English (below) · [🇨🇳 中文](#user-content-zh-section)（點這裡直接跳到下方摺疊區）

[![Star this Project](https://img.shields.io/badge/Star_this_Repo-f1c40f?style=for-the-badge&logo=github&logoColor=white&labelColor=222)](https://github.com/nextdreambuffer/ndb-forge-neo-ram-buttons) ![Version 1.0.0](https://img.shields.io/badge/Version-1.0.0-informational?style=for-the-badge) [![Forge Neo](https://img.shields.io/badge/Forge_Neo-Forge%20Neo-violet?style=for-the-badge)](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo) ![One-click](https://img.shields.io/badge/GPU%20VRAM%20%2F%20RAM-one--click-orange?style=for-the-badge) ![License MIT](https://img.shields.io/badge/License-MIT-yellowgreen?style=for-the-badge)

> Two small one-click buttons for **[Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)** — the `neo` build of sd-webui-forge-classic — that give memory back **without restarting**: free up GPU VRAM, or also release the model weights from system RAM.

## What it does

| Button | What it does | Keeps weights in RAM? | Next Generate |
| --- | --- | --- | --- |
| 🧹**Free VRAM** | Moves the active models off the GPU | Yes — kept for a fast reload | **Fast** (loads from RAM) |
| 🆒**Purge RAM** | Drops Forge's checkpoint cache, then runs garbage collection | No — weights released from RAM | **Slower** (reloads from disk) |

## Why two buttons?

Forge keeps your loaded model weights in **system RAM (DDR)** between generations, so the next one starts instantly.

*   **🧹 Free VRAM** hands the **GPU** memory back to the driver, but keeps the weights in RAM — your next Generate is fast.
*   **🆒 Purge RAM** goes further: it drops Forge's checkpoint cache and runs the garbage collector, so the weights are released from **RAM** too. Trade-off — the next Generate reloads the checkpoint from disk (a few seconds slower).

Use 🧹 when you just need the GPU back quickly. Use 🆒 when you also want the system RAM released (for example, to run something memory-heavy alongside).

## Where the buttons appear

A compact, right-aligned row of two small square buttons, sized to match the UI's own icon buttons.  
They sit **just to the left of the checkpoint Reload (🔄) button, on the same line** — in both the **txt2img** and **img2img** tabs.

Hover a button to see what it does (English tooltip).

Clicking shows a toast with how much VRAM / RAM was actually freed.

<img src="assets/20261203_144905_ram-buttons.jpg"
     alt="🧹 Free VRAM and 🆒 Purge RAM buttons, immediately left of the Reload (🔄) button"
     width="240">

## Install

**Option A — copy the folder (simplest)**

1.  Download or clone this repository.
2.  Copy the `ndb-forge-neo-ram-buttons` folder into your Forge `webui/extensions/` directory.
3.  Start (or restart) Forge. The two buttons now appear under **txt2img** and **img2img**.

**Option B — git clone**

```
cd webui/extensions
git clone https://github.com/nextdreambuffer/ndb-forge-neo-ram-buttons.git
```

## Requirements

*   **[Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)** (a Stable Diffusion WebUI Forge build)
*   **Tested on Forge Neo.** It only uses Forge's public memory APIs, so it should work on standard Forge too — but I've verified it on Forge Neo.
*   No extra dependencies — uses only Forge's built-in stack (`gradio`, `memory_management`, `sd_models`)

## Safety

Both buttons call **Forge's own public API** (`memory_management.unload_all_models()` and `sd_models.unload_model_weights()`). The worst case is just a model reload — it **can't corrupt a generation or a checkpoint**.

## Notes & limits

*   Some memory **cannot** be freed without closing Forge: the Python interpreter + the imported libraries (torch / transformers / diffusers / gradio, roughly 1.5–3 GB) and the CUDA context. Only closing the process releases those.
*   After 🆒 **Purge RAM**, the next Generate reloads the checkpoint from disk (a few seconds).
*   The buttons run on the web-server thread (`queue=False`) — instant, and they never take a slot in the generation queue.

## Contributors

Made with ❤️ by:

| | |
|:--:|:--|
| <img src="https://avatars.githubusercontent.com/nextdreambuffer?s=120&v=4" width="72" alt="nextdreambuffer" /> | **nextdreambuffer** — Creator & Maintainer<br/><a href="https://github.com/nextdreambuffer">github.com/nextdreambuffer</a> |

## License

Released under the [MIT License](./LICENSE).

<div align="center">
  <a href='https://ko-fi.com/O0V1270EGQ' target='_blank'><img width='159' height='40' style='border:0px;width:159px;height:40px;' src='https://storage.ko-fi.com/cdn/kofi4.png?v=6' border='0' alt='Buy Me a Coffee at ko-fi.com' /></a>
</div>

---

<a id="zh-section" name="zh-section"></a>

<details>
<summary><strong>🇨🇳 中文（點擊展開 / click to expand）</strong></summary>

**Language**: [🇬🇧 English](#user-content-en-top)（點這裡回到上方英文） · 🇨🇳 中文（這裡）

> 給 **[Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)**（sd-webui-forge-classic 的 `neo` 版本）加上兩顆一鍵小按鈕，**不用重啟**就能把佔用的記憶體釋放回系統——可以只放 GPU 的 VRAM，也可以連系統 RAM（DDR）一起放。

## 它做什麼

| 按鈕 | 動作 | 權重還留在 RAM？ | 下次 Generate |
|:-----|:-----|:-------------:|:-------------|
| 🧹 **Free VRAM** | 把載入中的 model 移出 GPU | 留著（下次好快載） | **快**（從 RAM 載回） |
| 🆒 **Purge RAM** | 連 Forge 的 checkpoint cache 一起丟掉、再做垃圾回收 | 不保留（連 RAM 一起放） | **慢一些**（要從磁碟重新載入） |

## 為什麼要兩顆？

Forge 會在兩次生成之間，把 model 的權重暫存在**系統 RAM（DDR）**裡，所以下一次生成幾乎不用等。

- **🧹 Free VRAM** 只把 **GPU** 上的記憶體還給 driver，權重仍留在 RAM，所以下次 Generate 很快。
- **🆒 Purge RAM** 做得更徹底：把 Forge 的 checkpoint cache 也丟掉、跑一次垃圾回收，權重連 **RAM** 一起釋放。代價是下次 Generate 要從磁碟重新載入 checkpoint，會慢上幾秒。

想快速把 GPU 騰出來，用 🧹 就好；要是連系統 RAM 也想一併釋放（例如還要同時跑很吃記憶體的程式），就用 🆒。

## 按鈕出現在哪

兩顆小方塊按鈕，排在畫面右邊（尺寸跟 UI 原本的圖示按鈕一樣大），位置就在 **checkpoint Reload（🔄）按鈕的左手邊、同一行**。在 **txt2img** 和 **img2img** 兩個分頁都會看到。

- 滑鼠指標停上去，會跳出它做什麼的說明（英文提示）。
- 點下去會彈出一個提示，告訴你實際釋放了幾 GB 的 VRAM / RAM。

<img src="assets/20261203_144905_ram-buttons.jpg"
     alt="🧹 Free VRAM 與 🆒 Purge RAM 按鈕，在 Reload（🔄）按鈕的正左邊"
     width="240">

## 安裝

**方式 A — 直接複製資料夾（最簡單）**

1. 下載或 clone 這個 repo。
2. 把 `ndb-forge-neo-ram-buttons` 整個資料夾複製到 Forge 的 `webui/extensions/` 裡。
3. 啟動（或重啟）Forge，兩顆按鈕就會出現在 **txt2img** 和 **img2img** 分頁裡。

**方式 B — git clone**

```bash
cd webui/extensions
git clone https://github.com/nextdreambuffer/ndb-forge-neo-ram-buttons.git
```

## 需求

- **[Forge Neo](https://github.com/Haoming02/sd-webui-forge-classic/tree/neo)**（Stable Diffusion WebUI Forge 的衍生版）
- **只在 Forge Neo 上測試過。** 它只用到 Forge 的公開 API，理論上一般 Forge 也能用，但我實際驗證的是 Forge Neo。
- 不用裝額外套件——只用 Forge 本身就有現成的東西（`gradio`、`memory_management`、`sd_models`）

## 安全性

兩顆按鈕都只呼叫 **Forge 內建的 API**（`memory_management.unload_all_models()` 和 `sd_models.unload_model_weights()`）。就算最壞的情況，也只是重新載入一次 model——**不會搞壞任何生成中的結果，也不會動到你的 checkpoint**。

## 注意事項

- 有些記憶體在 Forge 開著的時候是**放不掉的**：像是 Python 解譯器、已經 import 進來的套件（torch / transformers / diffusers / gradio，大約 1.5–3 GB），還有 CUDA context。這些只有把 Forge 整個關掉才會還給系統。
- 按了 🆒 **Purge RAM** 之後，下一次 Generate 會從磁碟重新載入 checkpoint（會慢幾秒）。
- 按鈕是在 web-server 執行緒上跑的（`queue=False`），所以按下去是即時的，也不會去佔生成佇列。

## 貢獻者（Contributors）

作者：

| | |
|:--:|:--|
| <img src="https://avatars.githubusercontent.com/nextdreambuffer?s=120&v=4" width="72" alt="nextdreambuffer" /> | **nextdreambuffer** — 作者 &amp; 維護者<br/><a href="https://github.com/nextdreambuffer">github.com/nextdreambuffer</a> |

## 授權

授權：[MIT License](./LICENSE)。

<div align="center">
  <a href='https://ko-fi.com/O0V1270EGQ' target='_blank'><img width='159' height='40' style='border:0px;width:159px;height:40px;' src='https://storage.ko-fi.com/cdn/kofi4.png?v=6' border='0' alt='Buy Me a Coffee at ko-fi.com' /></a>
</div>

</details>
