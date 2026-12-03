/*
 * ndb-forge-neo-ram-buttons  (v1.0.0)
 *
 * The two memory buttons (Free VRAM / Purge RAM) are placed NATIVELY by Python
 * (scripts/ram_buttons.py) inside the txt2img / img2img enqueue row, immediately
 * left of the checkpoint "Reload" button. So this script does NOT move anything
 * in the DOM -- it only sets ENGLISH hover tooltips on the two buttons.
 *
 * Gradio buttons have no native "tooltip" prop, so we set the standard HTML
 * `title` attribute (the browser's own tooltip). The elements are stable native
 * components, so a single successful apply is durable; a short retry loop just
 * covers the case where the script runs before the DOM is ready.
 *
 * Loaded automatically by Forge: extensions/<name>/javascript/*.js is injected
 * into <head> (modules/ui_gradio_extensions.py -> list_scripts("javascript", ".js")).
 */
(function () {
  "use strict";

  var TIPS = {
    free:
      "Free VRAM - offload the active models to system RAM (DDR) and clear the " +
      "CUDA cache. The checkpoint cache is kept, so the next Generate reloads quickly.",
    purge:
      "Purge RAM - also drop the checkpoint cache from system RAM (DDR) and run " +
      "garbage collection. The next Generate reloads from disk (a few seconds slower)."
  };

  var TARGETS = [
    { free: "rambtns_free_txt2img", purge: "rambtns_purge_txt2img" },
    { free: "rambtns_free_img2img", purge: "rambtns_purge_img2img" }
  ];

  function apply() {
    var allDone = true;
    for (var i = 0; i < TARGETS.length; i++) {
      var f = document.getElementById(TARGETS[i].free);
      var p = document.getElementById(TARGETS[i].purge);
      if (!f || !p) {
        allDone = false;
        continue;
      }
      f.title = TIPS.free;
      p.title = TIPS.purge;
    }
    return allDone;
  }

  function boot() {
    if (apply()) return;
    var tries = 0;
    var timer = setInterval(function () {
      if (apply()) {
        clearInterval(timer);
      } else if (++tries > 200) {
        clearInterval(timer); // ~60s cap
      }
    }, 300);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
