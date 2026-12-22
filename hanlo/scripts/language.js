/**
 * Language picker disclosure & hash preservation across Hanlo pages.
 * Native <details> and <a> links remain usable without JavaScript.
 */
(function () {
  "use strict";

  function updateLinks() {
    var links = document.querySelectorAll(".language-picker .lang a");
    for (var i = 0; i < links.length; i++) {
      links[i].hash = window.location.hash;
    }
  }

  updateLinks();
  window.addEventListener("hashchange", updateLinks);

  var picker = document.querySelector(".language-picker");
  if (!picker) return;

  var trigger = picker.querySelector("summary");
  var items = Array.prototype.slice.call(picker.querySelectorAll(".lang a"));

  function dismiss(event) {
    if (!picker.contains(event.target)) {
      picker.open = false;
    }
  }

  document.addEventListener("click", dismiss);
  document.addEventListener("focusin", dismiss);
  window.addEventListener("pageshow", function (event) {
    if (event.persisted) picker.open = false;
  });

  picker.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && picker.open) {
      picker.open = false;
      if (trigger) trigger.focus();
      return;
    }
    if (event.key !== "ArrowDown" && event.key !== "ArrowUp") return;
    if (!items.length) return;
    event.preventDefault();
    picker.open = true;
    var step = event.key === "ArrowDown" ? 1 : -1;
    var index = items.indexOf(event.target);
    var start = step === 1 ? 0 : items.length - 1;
    var next = index < 0 ? start : (index + step + items.length) % items.length;
    items[next].focus();
  });
})();
