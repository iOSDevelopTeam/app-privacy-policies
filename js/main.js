(() => {
  const html = document.documentElement;
  const LANG_KEY = "justdoios-lang";
  const finePointer = window.matchMedia("(pointer: fine)").matches;
  const reduceMq = window.matchMedia("(prefers-reduced-motion: reduce)");

  function storageGet(key) {
    try {
      return window.localStorage.getItem(key);
    } catch {
      return null;
    }
  }

  function storageSet(key, val) {
    try {
      window.localStorage.setItem(key, val);
    } catch {
      // Ignore storage errors
    }
  }

  function currentLang() {
    return html.dataset.lang === "zh" ? "zh" : "en";
  }

  // =========================================================================
  // 1. Declarative Bilingual Synchronization (text, title, aria, src, href)
  // =========================================================================
  const nav = document.querySelector(".nav");
  const menuBtn = document.querySelector("[data-menu]");

  function syncMenuAria() {
    if (!menuBtn || !nav) return;
    const isOpen = nav.classList.contains("is-open");
    const zh = currentLang() === "zh";
    menuBtn.setAttribute("aria-expanded", String(isOpen));
    const label = isOpen
      ? zh
        ? menuBtn.getAttribute("data-aria-close-zh") || "关闭菜单"
        : menuBtn.getAttribute("data-aria-close-en") || "Close menu"
      : zh
        ? menuBtn.getAttribute("data-aria-open-zh") || "打开菜单"
        : menuBtn.getAttribute("data-aria-open-en") || "Open menu";
    menuBtn.setAttribute("aria-label", label);
  }

  function syncLocalizedAssets() {
    const isZh = currentLang() === "zh";
    document.querySelectorAll("[data-src-en][data-src-zh]").forEach((img) => {
      const val = img.getAttribute(isZh ? "data-src-zh" : "data-src-en");
      if (val && img.getAttribute("src") !== val) img.setAttribute("src", val);
    });
    document.querySelectorAll("[data-alt-en][data-alt-zh]").forEach((img) => {
      const val = img.getAttribute(isZh ? "data-alt-zh" : "data-alt-en");
      if (val) img.setAttribute("alt", val);
    });
    document.querySelectorAll("[data-href-en][data-href-zh]").forEach((link) => {
      const val = link.getAttribute(isZh ? "data-href-zh" : "data-href-en");
      if (val) link.setAttribute("href", val);
    });
  }

  function applyLang(lang, persist) {
    const normalized = lang === "zh" ? "zh" : "en";
    const isZh = normalized === "zh";
    html.dataset.lang = normalized;
    html.lang = isZh ? "zh-CN" : "en";
    if (persist) storageSet(LANG_KEY, normalized);

    const nextTitle = html.getAttribute(isZh ? "data-title-zh" : "data-title-en");
    if (nextTitle) document.title = nextTitle;

    document.querySelectorAll("[data-aria-en][data-aria-zh]").forEach((node) => {
      const val = node.getAttribute(isZh ? "data-aria-zh" : "data-aria-en");
      if (val) node.setAttribute("aria-label", val);
    });

    document.querySelectorAll("[data-set-lang]").forEach((btn) => {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-set-lang") === normalized));
    });

    syncLocalizedAssets();
    syncMenuAria();
  }

  const stored = storageGet(LANG_KEY);
  const initialLang =
    stored === "zh" || stored === "en"
      ? stored
      : html.dataset.lang === "zh"
        ? "zh"
        : (navigator.language || "").toLowerCase().startsWith("zh")
          ? "zh"
          : "en";
  applyLang(initialLang, false);

  document.querySelectorAll("[data-set-lang]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.getAttribute("data-set-lang");
      if (target && target !== currentLang()) applyLang(target, true);
    });
  });

  // =========================================================================
  // 2. Year Calibration, Sticky Header & Mobile Drawer
  // =========================================================================
  const year = String(new Date().getFullYear());
  document.querySelectorAll("[data-year]").forEach((node) => {
    node.textContent = year;
  });

  const header = document.querySelector(".site-header");
  const onScroll = () => {
    if (!header) return;
    header.classList.toggle("is-scrolled", window.scrollY > 8);
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });

  function closeMenu(restoreFocus) {
    if (!nav || !nav.classList.contains("is-open")) return;
    nav.classList.remove("is-open");
    syncMenuAria();
    if (restoreFocus && menuBtn) menuBtn.focus();
  }

  if (menuBtn && nav) {
    menuBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      nav.classList.toggle("is-open");
      syncMenuAria();
    });

    nav.querySelectorAll(".nav-links a").forEach((link) => {
      link.addEventListener("click", () => closeMenu(false));
    });

    document.addEventListener("click", (e) => {
      if (header && !header.contains(e.target)) closeMenu(false);
    });

    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeMenu(true);
    });

    const wideMq = window.matchMedia("(min-width: 861px)");
    const onWideChange = (ev) => {
      if (ev.matches) closeMenu(false);
    };
    if (wideMq.addEventListener) wideMq.addEventListener("change", onWideChange);
    else if (wideMq.addListener) wideMq.addListener(onWideChange);
  }

  // =========================================================================
  // 3. Hero Interactive App Switcher + 3D Titanium iPhone Gyroscope Tilt
  // =========================================================================
  const stagePickers = document.querySelectorAll("[data-stage-pick]");
  const stageScreens = document.querySelectorAll("[data-stage-screen]");

  stagePickers.forEach((btn) => {
    btn.addEventListener("click", () => {
      const appId = btn.getAttribute("data-stage-pick");
      if (!appId) return;
      document.body.dataset.stageApp = appId;
      stagePickers.forEach((b) => {
        b.setAttribute("aria-pressed", String(b.getAttribute("data-stage-pick") === appId));
      });
      stageScreens.forEach((sc) => {
        sc.classList.toggle("is-active", sc.getAttribute("data-stage-screen") === appId);
      });
    });
  });

  const rig = document.getElementById("iphone-rig");
  const heroSection = document.querySelector(".hero");
  const glare = document.querySelector(".iphone-glare");

  if (rig && heroSection && finePointer && !reduceMq.matches) {
    heroSection.addEventListener(
      "pointermove",
      (e) => {
        const rect = heroSection.getBoundingClientRect();
        const nx = (e.clientX - rect.left) / rect.width - 0.5;
        const ny = (e.clientY - rect.top) / rect.height - 0.5;
        const rotY = nx * 16;
        const rotX = -ny * 12;
        rig.style.transform = `rotateX(${rotX.toFixed(2)}deg) rotateY(${rotY.toFixed(2)}deg)`;
        if (glare) {
          glare.style.setProperty("--gx", `${(50 + nx * 70).toFixed(1)}%`);
          glare.style.setProperty("--gy", `${(40 + ny * 70).toFixed(1)}%`);
        }
      },
      { passive: true }
    );

    heroSection.addEventListener("pointerleave", () => {
      rig.style.transform = "rotateX(0deg) rotateY(0deg)";
      if (glare) {
        glare.style.setProperty("--gx", "30%");
        glare.style.setProperty("--gy", "20%");
      }
    });
  }

  // =========================================================================
  // 4. InkReads Interactive Real Screenshot Deck
  // =========================================================================
  const shotImg = document.getElementById("inkreads-shot-img");
  const shotTabs = document.querySelectorAll("[data-shot-tab]");
  let shotSwapTimer = null;

  if (shotImg && shotTabs.length) {
    shotTabs.forEach((tab) => {
      tab.addEventListener("click", () => {
        if (tab.getAttribute("aria-pressed") === "true") return;
        shotTabs.forEach((t) => t.setAttribute("aria-pressed", String(t === tab)));

        const srcEn = tab.getAttribute("data-shot-en");
        const srcZh = tab.getAttribute("data-shot-zh");
        const altEn = tab.getAttribute("data-shot-alt-en");
        const altZh = tab.getAttribute("data-shot-alt-zh");

        shotImg.classList.add("is-swapping");
        window.clearTimeout(shotSwapTimer);
        shotSwapTimer = window.setTimeout(() => {
          if (srcEn && srcZh) {
            shotImg.setAttribute("data-src-en", srcEn);
            shotImg.setAttribute("data-src-zh", srcZh);
            shotImg.setAttribute("src", currentLang() === "zh" ? srcZh : srcEn);
          }
          if (altEn && altZh) {
            shotImg.setAttribute("data-alt-en", altEn);
            shotImg.setAttribute("data-alt-zh", altZh);
            shotImg.setAttribute("alt", currentLang() === "zh" ? altZh : altEn);
          }
          shotImg.classList.remove("is-swapping");
        }, 160);
      });
    });
  }

  // =========================================================================
  // 5. Hanlo Real Native Mandarin MP3 Audio Player
  // =========================================================================
  let activeAudio = null;
  let activeAudioBtn = null;

  function clearAudioState() {
    if (activeAudioBtn) {
      activeAudioBtn.classList.remove("is-playing");
      activeAudioBtn = null;
    }
  }

  document.querySelectorAll("[data-audio-src]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const src = btn.getAttribute("data-audio-src");
      if (!src) return;

      if (activeAudio) {
        activeAudio.pause();
        activeAudio.currentTime = 0;
      }
      clearAudioState();

      const audio = new Audio(src);
      activeAudio = audio;
      activeAudioBtn = btn;
      btn.classList.add("is-playing");

      audio.addEventListener("ended", clearAudioState);
      audio.addEventListener("error", clearAudioState);
      audio.play().catch(clearAudioState);
    });
  });

  // =========================================================================
  // 6. Magnetic Tactile Buttons
  // =========================================================================
  if (finePointer && !reduceMq.matches) {
    document.querySelectorAll("[data-magnetic]").forEach((btn) => {
      btn.addEventListener("pointermove", (e) => {
        const rect = btn.getBoundingClientRect();
        const dx = ((e.clientX - rect.left) / rect.width - 0.5) * 12;
        const dy = ((e.clientY - rect.top) / rect.height - 0.5) * 8;
        btn.style.transform = `translate3d(${dx.toFixed(1)}px, ${dy.toFixed(1)}px, 0)`;
      });
      btn.addEventListener("pointerleave", () => {
        btn.style.transform = "";
      });
    });
  }

  // =========================================================================
  // 7. Copy Email with Bilingual Toast
  // =========================================================================
  const toastEl = document.getElementById("site-toast");
  let toastTimer = null;

  function showToast(message) {
    if (!toastEl) return;
    window.clearTimeout(toastTimer);
    toastEl.textContent = message;
    toastEl.classList.add("is-visible");
    toastTimer = window.setTimeout(() => {
      toastEl.classList.remove("is-visible");
    }, 2600);
  }

  async function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(text);
        return true;
      } catch {
        // Fallback below
      }
    }
    try {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      const ok = document.execCommand("copy");
      document.body.removeChild(ta);
      return Boolean(ok);
    } catch {
      return false;
    }
  }

  document.querySelectorAll("[data-copy-email]").forEach((btn) => {
    let resetTimer = null;
    const defaultEn = btn.querySelector("[data-copy-default][data-en]");
    const defaultZh = btn.querySelector("[data-copy-default][data-zh]");
    const doneEn = btn.querySelector("[data-copy-done][data-en]");
    const doneZh = btn.querySelector("[data-copy-done][data-zh]");

    btn.addEventListener("click", async () => {
      const email = btn.getAttribute("data-copy-email") || "inkreads@163.com";
      const ok = await copyText(email);
      const zh = currentLang() === "zh";

      if (ok) {
        if (defaultEn && doneEn) {
          defaultEn.hidden = true;
          doneEn.hidden = false;
        }
        if (defaultZh && doneZh) {
          defaultZh.hidden = true;
          doneZh.hidden = false;
        }
        showToast(zh ? `已复制 ${email}` : `Copied ${email}`);
        window.clearTimeout(resetTimer);
        resetTimer = window.setTimeout(() => {
          if (defaultEn && doneEn) {
            defaultEn.hidden = false;
            doneEn.hidden = true;
          }
          if (defaultZh && doneZh) {
            defaultZh.hidden = false;
            doneZh.hidden = true;
          }
        }, 2000);
      } else {
        showToast(zh ? `请手动复制：${email}` : `Please copy manually: ${email}`);
      }
    });
  });

  // =========================================================================
  // 8. Progressive Scroll Reveal
  // =========================================================================
  const revealNodes = document.querySelectorAll("[data-reveal]");
  if (revealNodes.length) {
    if (!reduceMq.matches && "IntersectionObserver" in window) {
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-in");
              io.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.1, rootMargin: "0px 0px -24px 0px" }
      );
      revealNodes.forEach((node) => io.observe(node));
    } else {
      revealNodes.forEach((node) => node.classList.add("is-in"));
    }
  }
})();
