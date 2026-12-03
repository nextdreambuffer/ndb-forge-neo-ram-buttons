"""
ndb-forge-neo-ram-buttons · scripts/ram_buttons.py
====================================================

Two compact icon buttons for Forge / Forge Neo that hand memory back
**without restarting**:

  🧹  Free VRAM   → unload the active models to DDR (CPU) and clear the CUDA
                    cache. The checkpoint cache (model_data.sd_model) is KEPT,
                    so the next Generate reloads fast. Frees GPU VRAM.

  🆒  Purge RAM   → Forge's own ``sd_models.unload_model_weights()``: also
                    drops the checkpoint cache and runs gc.collect(), so the
                    weights are released from system RAM (DDR) too. The next
                    Generate reloads from disk (a few seconds slower).

Both are pure Forge public API — the worst case is a model reload, never a
corrupted generation.

  Free VRAM  : backend.memory_management.unload_all_models()
  Purge RAM  : modules.sd_models.unload_model_weights()

MIT licensed.
"""

from __future__ import annotations

import gc

import gradio as gr

from modules import scripts

__version__ = "1.0.0"


def _gpu():
    """(free_gb, total_gb) for Forge's active CUDA device, or None."""
    try:
        import torch
        from backend import memory_management

        dev = memory_management.get_torch_device()
        if getattr(dev, "type", None) == "cuda":
            free, total = torch.cuda.mem_get_info(dev)
            return free / (1024 ** 3), total / (1024 ** 3)
    except Exception:
        pass
    return None


def _rss_gb():
    """This process's resident set (Forge's own RAM/DDR footprint), or None."""
    try:
        import psutil

        return psutil.Process().memory_info().rss / (1024 ** 3)
    except Exception:
        return None


def _free_vram():
    """Offload active models to DDR; keep the cache for a fast reload."""
    g0, r0 = _gpu(), _rss_gb()
    try:
        from backend import memory_management

        memory_management.unload_all_models()
        memory_management.soft_empty_cache(True)
    except Exception as e:
        return gr.Error(f"Couldn't free VRAM: {e}")

    g1 = _gpu()
    dv = (g1[0] - g0[0]) if (g0 and g1) else None
    if dv is not None and dv > 0.01:
        return gr.Info(f"🧹 Freed **{dv:.2f} GB** VRAM — weights kept in DDR (fast reload).")
    return gr.Info("🧹 VRAM already clear — weights kept in DDR (fast reload).")


def _purge_ram():
    """Drop the checkpoint cache too, so DDR (system RAM) is released as well."""
    g0, r0 = _gpu(), _rss_gb()
    try:
        from modules import sd_models

        sd_models.unload_model_weights()
    except Exception as e:
        return gr.Error(f"Couldn't purge RAM: {e}")

    gc.collect()
    g1, r1 = _gpu(), _rss_gb()
    dv = (g1[0] - g0[0]) if (g0 and g1) else None
    dr = (r1 - r0) if (r0 is not None and r1 is not None) else None

    parts = ["🆒 Purged models from **VRAM + DDR**"]
    if dv is not None and dv > 0.01:
        parts.append(f"VRAM −{dv:.2f} GB")
    if dr is not None and dr > 0.01:
        parts.append(f"RAM −{dr:.2f} GB")
    if len(parts) == 1:
        parts.append("already clear")
    parts.append("· next Generate reloads from disk (slower)")
    return gr.Info(" — ".join(parts))


# Compact square icon buttons, sized to match the small reload/refresh button.
#
# The host (Forge) renders the enqueue wrapper as a vertical stack (the
# full-width checkpoint dropdown pushes every child onto its own line), so we do
# NOT try to re-flow that wrapper. Instead we build our OWN tight horizontal row
# and -- crucially -- pull the host's reload (refresh) button INTO that row. The
# row becomes a single child of the wrapper, and inside it the two icons sit
# immediately LEFT of the reload, all on ONE line. The full-width items
# (checkpoint dropdown, the primary Enqueue button) keep their own lines.
_CSS = """
<style>
#rambtns_line_txt2img,
#rambtns_line_img2img {
  display: flex !important;
  flex-direction: row !important;
  flex-wrap: nowrap !important;
  align-items: center !important;
  justify-content: flex-start !important;
  width: auto !important;
  min-width: 0 !important;
  flex: 0 0 auto !important;
  margin: 2px 0 !important;
  margin-left: auto !important;
  padding: 0 !important;
  gap: 8px !important;
}
/* The two icons must look IDENTICAL to the host's native tool buttons (the
   reload button and the [save/copy/trash] row), which use .gradio-button.tool:
   2.2em x 2.4em, 0.5em radius, and NO custom background (they inherit the
   theme's button fill). So we match that exact sizing and do NOT override the
   background -- this is what makes the size and colour line up. */
.rambtn {
  box-sizing: border-box !important;
  width: 2.2em !important;
  min-width: 2.2em !important;
  max-width: 2.2em !important;
  height: 2.4em !important;
  min-height: 2.4em !important;
  border-radius: 0.5em !important;
  padding: 0 !important;
  margin: 0 !important;
  flex: 0 0 auto !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  line-height: 1em !important;
}
</style>
"""


def _root():
    """The top-level gr.Blocks instance, or None if not inside a build."""
    try:
        from gradio.context import Context

        return Context.root_block
    except Exception:
        return None


def _find(root, elem_id):
    """First rendered block with the given elem_id, or None."""
    if root is None:
        return None
    try:
        for b in root.blocks.values():
            if getattr(b, "elem_id", None) == elem_id:
                return b
    except Exception:
        return None
    return None


def _detach(btn):
    """Remove btn from its current parent's children (no-op if already free)."""
    p = getattr(btn, "parent", None)
    if p is not None:
        try:
            if btn in p.children:
                p.children.remove(btn)
        except Exception:
            pass


def _place_line(tab, park, line):
    """
    Put our two icons on the SAME line as the host's reload (refresh) button,
    immediately LEFT of it.

    The host's enqueue wrapper is rendered as a vertical stack (the full-width
    checkpoint dropdown pushes every child onto its own line), so re-flowing it
    is not reliable. Instead we build our OWN horizontal row and pull the
    host's reload button INTO it: the row becomes a single child of the wrapper,
    and inside it the two icons sit immediately left of the reload, all on one
    line. The dropdown and the primary Enqueue button keep their own lines.

    Returns True on success. On any failure the row is left in the parking row
    (which stays visible) as a fallback.
    """
    root = _root()
    wrapper = _find(root, f"{tab}_enqueue_wrapper")
    if wrapper is None:
        return False

    # Pull the host's reload (refresh) button out of the wrapper and into our row,
    # so the two icons end up immediately LEFT of it on the same line. The reload
    # button's click handler is bound to the component, not its parent, so moving
    # it is safe.
    reload_btn = _find(root, f"refresh_{tab}_checkpoint")
    if reload_btn is not None:
        _detach(reload_btn)
        line.add(reload_btn)  # line is now [free, purge, reload]

    # Move our row into the wrapper, before the Enqueue button.
    _detach(line)
    wrapper.add(line)
    enqueue = _find(root, f"{tab}_enqueue")
    if enqueue is not None and enqueue in wrapper.children:
        try:
            idx = wrapper.children.index(enqueue)
            wrapper.children.remove(line)
            wrapper.children.insert(idx, line)
        except Exception:
            return False

    # The parking row is now empty -> hide it so it takes no vertical space.
    try:
        park.visible = False
    except Exception:
        pass
    return True


class RamButtonsScript(scripts.Script):
    # No accordion / group box around our controls, so we add ZERO extra vertical
    # space (the buttons live in the enqueue row; only the hidden parking row and
    # a 0px <style> block remain in the scripts area).
    create_group = False

    def title(self):
        return "RAM Buttons"

    def show(self, is_img2img):
        return scripts.AlwaysVisible

    def ui(self, is_img2img):
        tab = "img2img" if is_img2img else "txt2img"
        gr.HTML(_CSS)

        # Build the two buttons inside ONE tight horizontal row (a gr.Row). The
        # row's initial parent is the parking row below; the host's reload button
        # is pulled into this same row at placement time. If the enqueue wrapper
        # is missing, the row stays here (visible) as a fallback.
        with gr.Row(elem_id=f"rambtns_row_{tab}") as park:
            with gr.Row(elem_id=f"rambtns_line_{tab}") as line:
                free_btn = gr.Button(
                    "\U0001F9F9",
                    elem_classes=["rambtn"],
                    elem_id=f"rambtns_free_{tab}",
                )
                purge_btn = gr.Button(
                    "\U0001F192",
                    elem_classes=["rambtn"],
                    elem_id=f"rambtns_purge_{tab}",
                )

        # queue=False -> runs on the web-server thread: instant, and never takes a
        # slot in the generation queue.
        free_btn.click(fn=_free_vram, queue=False, show_progress=False)
        purge_btn.click(fn=_purge_ram, queue=False, show_progress=False)

        # Native placement: pull the host's reload button into our row so the two
        # icons sit immediately LEFT of it on the SAME line (stable, no DOM
        # manipulation). If the enqueue wrapper is absent, the row stays in the
        # (visible) parking row instead.
        _place_line(tab, park, line)
        return []


# NOTE: keep this ASCII-only. A non-ASCII char here raises UnicodeEncodeError on
# a cp950 (Traditional-Chinese) Windows console, and Forge's script loader
# (modules/scripts.py) wraps imports in try/except — so a failing print would
# silently drop the whole extension and the buttons would never appear.
print(f"[ram-buttons] loaded v{__version__} (Free VRAM + Purge RAM)", flush=True)
