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
      // Ignore restricted storage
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

    document.querySelectorAll("[data-alt-en][data-alt-zh]").forEach((img) => {
      const val = img.getAttribute(isZh ? "data-alt-zh" : "data-alt-en");
      if (val) img.setAttribute("alt", val);
    });

    document.querySelectorAll("[data-src-en][data-src-zh]").forEach((img) => {
      const val = img.getAttribute(isZh ? "data-src-zh" : "data-src-en");
      if (val && img.getAttribute("src") !== val) img.setAttribute("src", val);
    });

    document.querySelectorAll("[data-href-en][data-href-zh]").forEach((link) => {
      const val = link.getAttribute(isZh ? "data-href-zh" : "data-href-en");
      if (val) link.setAttribute("href", val);
    });

    document.querySelectorAll("[data-set-lang]").forEach((btn) => {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-set-lang") === normalized));
    });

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
    header.classList.toggle("is-scrolled", window.scrollY > 12);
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
  // 3. Magnetic Spring Buttons & Optical Cursor Aura
  // =========================================================================
  if (finePointer && !reduceMq.matches) {
    document.querySelectorAll("[data-magnetic]").forEach((btn) => {
      btn.addEventListener("pointermove", (e) => {
        const rect = btn.getBoundingClientRect();
        const dx = ((e.clientX - rect.left) / rect.width - 0.5) * 14;
        const dy = ((e.clientY - rect.top) / rect.height - 0.5) * 10;
        btn.style.transform = `translate3d(${dx.toFixed(1)}px, ${dy.toFixed(1)}px, 0)`;
      });
      btn.addEventListener("pointerleave", () => {
        btn.style.transform = "";
      });
    });

    const aura = document.querySelector(".cursor-aura");
    if (aura) {
      let ax = -500, ay = -500, tx = -500, ty = -500;
      let auraActive = false;
      document.addEventListener(
        "pointermove",
        (e) => {
          tx = e.clientX - 170;
          ty = e.clientY - 170;
          if (!auraActive) {
            auraActive = true;
            aura.classList.add("is-active");
          }
        },
        { passive: true }
      );
      document.addEventListener("pointerleave", () => {
        auraActive = false;
        aura.classList.remove("is-active");
      });
      const stepAura = () => {
        if (auraActive) {
          ax += (tx - ax) * 0.14;
          ay += (ty - ay) * 0.14;
          aura.style.transform = `translate3d(${ax.toFixed(1)}px, ${ay.toFixed(1)}px, 0)`;
        }
        window.requestAnimationFrame(stepAura);
      };
      window.requestAnimationFrame(stepAura);
    }
  }

  // =========================================================================
  // 4. Copy Email with Accessible Bilingual Toast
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
  // 5. Full-Viewport 3D Magnetic Particle Spatial Squircle + Orbital Engine
  // =========================================================================
  const heroCanvas = document.getElementById("hero-canvas");
  if (heroCanvas && heroCanvas.getContext) {
    const ctx = heroCanvas.getContext("2d");
    const heroEl = document.querySelector(".hero");
    const isMobile = window.innerWidth < 768;
    const COUNT = isMobile ? 750 : 1500;

    let w = window.innerWidth;
    let h = window.innerHeight;
    let dpr = Math.min(window.devicePixelRatio || 1, 2);
    let rafId = null;
    let inView = true;
    let startTime = null;
    let elapsed = 0;

    const pointer = { x: -9999, y: -9999, active: false, vx: 0, vy: 0, nx: 0, ny: 0 };
    let smoothNX = 0;
    let smoothNY = 0;
    let scrollProgress = 0;

    // Superellipse (iOS Squircle) parametric coordinate helper: |x|^n + |y|^n = r^n (n = 4.2)
    function squirclePoint(theta, radius) {
      const c = Math.cos(theta);
      const s = Math.sin(theta);
      const exp = 2 / 4.2;
      return {
        x: Math.sign(c) * Math.pow(Math.abs(c), exp) * radius,
        y: Math.sign(s) * Math.pow(Math.abs(s), exp) * radius,
      };
    }

    const particles = new Array(COUNT);
    for (let i = 0; i < COUNT; i++) {
      const h1 = Math.sin(i * 12.9898 + 78.233) * 43758.5453;
      const r1 = h1 - Math.floor(h1);
      const h2 = Math.sin(i * 39.346 + 11.135) * 24634.6345;
      const r2 = h2 - Math.floor(h2);
      const h3 = Math.sin(i * 73.156 + 52.235) * 19532.4567;
      const r3 = h3 - Math.floor(h3);

      let type; // 0 = iOS Squircle 3D ribbon, 1 = intersecting cyan orbital ring, 2 = luminous core, 3 = deep dust
      if (i < COUNT * 0.44) type = 0;
      else if (i < COUNT * 0.72) type = 1;
      else if (i < COUNT * 0.89) type = 2;
      else type = 3;

      if (type === 2) {
        const phi = Math.acos(1 - 2 * r1);
        const theta = r2 * Math.PI * 2;
        const rad = 0.06 + Math.pow(r3, 0.75) * 0.2;
        particles[i] = {
          type,
          bx: rad * Math.sin(phi) * Math.cos(theta),
          by: rad * Math.sin(phi) * Math.sin(theta),
          bz: rad * Math.cos(phi),
          ox: 0, oy: 0, vx: 0, vy: 0,
          size: 1.0 + r1 * 1.45,
          color: r2 > 0.65 ? "#FFFFFF" : r2 > 0.28 ? "#00E5CC" : "#4DA6FF",
          alpha: 0.45 + r3 * 0.52,
        };
        continue;
      }

      if (type === 0) {
        // Sculpted 3D iOS App Squircle spatial layers
        particles[i] = {
          type,
          angle: r1 * Math.PI * 2,
          baseRadius: 0.56 + (r2 - 0.5) * 0.14,
          spreadZ: (r3 - 0.5) * 0.22,
          speed: 0.13 + r2 * 0.07,
          ox: 0, oy: 0, vx: 0, vy: 0,
          size: 1.0 + r3 * 1.6,
          color: r1 > 0.78 ? "#A3D4FF" : r1 > 0.22 ? "#0A84FF" : "#3B8BFF",
          alpha: 0.42 + r2 * 0.56,
        };
      } else if (type === 1) {
        // Intersecting luminous Tech Cyan orbital ring
        particles[i] = {
          type,
          angle: r2 * Math.PI * 2,
          baseRadius: 0.74 + (r1 - 0.5) * 0.12,
          spreadZ: (r3 - 0.5) * 0.045,
          speed: -(0.12 + (1 - r1) * 0.09),
          ox: 0, oy: 0, vx: 0, vy: 0,
          size: 1.0 + r3 * 1.5,
          color: r3 > 0.72 ? "#E0FFFA" : "#00E5CC",
          alpha: 0.4 + r1 * 0.58,
        };
      } else {
        particles[i] = {
          type,
          angle: r2 * Math.PI * 2,
          baseRadius: 0.92 + r1 * 0.85,
          spreadZ: (r3 - 0.5) * 1.05,
          speed: 0.03,
          ox: 0, oy: 0, vx: 0, vy: 0,
          size: 0.8 + r1 * 1.1,
          color: r2 > 0.5 ? "#B8D4FF" : "#5A86CC",
          alpha: 0.22 + r2 * 0.34,
        };
      }
    }

    function rotate3D(x, y, z, rx, ry, rz) {
      const cx = Math.cos(rx), sx = Math.sin(rx);
      const y1 = y * cx - z * sx;
      const z1 = y * sx + z * cx;
      const cy = Math.cos(ry), sy = Math.sin(ry);
      const x2 = x * cy + z1 * sy;
      const z2 = -x * sy + z1 * cy;
      const cz = Math.cos(rz), sz = Math.sin(rz);
      return {
        x: x2 * cz - y1 * sz,
        y: x2 * sz + y1 * cz,
        z: z2,
      };
    }

    function resizeHero() {
      const rect = heroCanvas.getBoundingClientRect();
      if (!rect.width) return;
      w = rect.width;
      h = rect.height;
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      heroCanvas.width = Math.round(w * dpr);
      heroCanvas.height = Math.round(h * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      if (reduceMq.matches || rafId === null) renderHero(elapsed);
    }

    function updateScrollProgress() {
      if (!heroEl) return;
      const maxS = Math.max(heroEl.offsetHeight, 1);
      scrollProgress = Math.min(Math.max(window.scrollY / maxS, 0), 1.2);
    }

    function renderHero(ms) {
      const t = ms * 0.001;
      smoothNX += (pointer.nx - smoothNX) * 0.05;
      smoothNY += (pointer.ny - smoothNY) * 0.05;

      ctx.globalCompositeOperation = "source-over";
      ctx.fillStyle = "#020612";
      ctx.fillRect(0, 0, w, h);

      const centerX = w * (w < 860 ? 0.52 : 0.64);
      const centerY = h * (w < 860 ? 0.36 : 0.44);
      const zoom = 1 + scrollProgress * 0.82;
      const scale = Math.min(w, h) * 0.62 * zoom;
      const focal = 2.6;

      const coreGlow = ctx.createRadialGradient(centerX, centerY, 0, centerX, centerY, scale * 0.72);
      coreGlow.addColorStop(0, "rgba(0, 229, 204, 0.24)");
      coreGlow.addColorStop(0.3, "rgba(10, 132, 255, 0.28)");
      coreGlow.addColorStop(0.64, "rgba(7, 26, 69, 0.16)");
      coreGlow.addColorStop(1, "rgba(2, 6, 18, 0)");
      ctx.fillStyle = coreGlow;
      ctx.fillRect(0, 0, w, h);

      ctx.globalCompositeOperation = "lighter";

      const tiltX = smoothNY * 0.36 + scrollProgress * 0.35;
      const tiltY = smoothNX * 0.42 + t * 0.09;

      const energized = [];
      const interactRadius = isMobile ? 95 : 155;
      const interactSq = interactRadius * interactRadius;

      for (let i = 0; i < COUNT; i++) {
        const p = particles[i];
        let x3, y3, z3;

        if (p.type === 2) {
          const r = rotate3D(p.bx, p.by, p.bz, t * 0.24 + tiltX, t * 0.32 + tiltY, 0.2);
          x3 = r.x; y3 = r.y; z3 = r.z;
        } else if (p.type === 0) {
          const a = p.angle + t * p.speed;
          const sq = squirclePoint(a, p.baseRadius);
          const r = rotate3D(sq.x, sq.y, p.spreadZ, 0.48 + tiltX, -0.35 + tiltY * 0.75, -0.28);
          x3 = r.x; y3 = r.y; z3 = r.z;
        } else if (p.type === 1) {
          const a = p.angle + t * p.speed;
          const lx = Math.cos(a) * p.baseRadius;
          const lz = Math.sin(a) * p.baseRadius;
          const r = rotate3D(lx, p.spreadZ, lz, 0.95 - tiltX * 0.65, 0.4 + tiltY * 0.65, 0.52);
          x3 = r.x; y3 = r.y; z3 = r.z;
        } else {
          const a = p.angle + t * p.speed;
          const r = rotate3D(
            Math.cos(a) * p.baseRadius,
            p.spreadZ,
            Math.sin(a) * p.baseRadius,
            tiltX * 0.25,
            tiltY * 0.25,
            0
          );
          x3 = r.x; y3 = r.y; z3 = r.z;
        }

        const depth = focal - z3;
        if (depth <= 0.2) continue;
        const persp = focal / depth;
        let sx = centerX + x3 * scale * persp;
        let sy = centerY + y3 * scale * persp;

        if (pointer.active && !reduceMq.matches) {
          const dx = sx + p.ox - pointer.x;
          const dy = sy + p.oy - pointer.y;
          const dSq = dx * dx + dy * dy;
          if (dSq < interactSq && dSq > 1) {
            const dist = Math.sqrt(dSq);
            const force = 1 - dist / interactRadius;
            const push = force * force * 6.5;
            p.vx += (dx / dist) * push - (dy / dist) * force * 2.4 + pointer.vx * force * 0.14;
            p.vy += (dy / dist) * push + (dx / dist) * force * 2.4 + pointer.vy * force * 0.14;
            if (energized.length < 44 && force > 0.35) {
              energized.push({ x: sx + p.ox, y: sy + p.oy, f: force });
            }
          }
        }

        p.vx += -p.ox * 0.055;
        p.vy += -p.oy * 0.055;
        p.vx *= 0.84;
        p.vy *= 0.84;
        p.ox += p.vx;
        p.oy += p.vy;

        sx += p.ox;
        sy += p.oy;

        if (sx < -20 || sx > w + 20 || sy < -20 || sy > h + 20) continue;

        const depthAlpha = Math.min(1, Math.max(0.12, (z3 + 1.35) / 2.2));
        const rSize = Math.max(0.6, p.size * persp * (0.75 + depthAlpha * 0.45));

        ctx.globalAlpha = p.alpha * depthAlpha * Math.max(0.15, 1 - scrollProgress * 0.55);
        ctx.fillStyle = p.color;
        ctx.beginPath();
        ctx.arc(sx, sy, rSize, 0, Math.PI * 2);
        ctx.fill();
      }

      if (energized.length > 2) {
        ctx.lineWidth = 0.85;
        for (let i = 0; i < energized.length; i++) {
          for (let j = i + 1; j < energized.length; j++) {
            const a = energized[i];
            const b = energized[j];
            const distSq = (a.x - b.x) * (a.x - b.x) + (a.y - b.y) * (a.y - b.y);
            if (distSq < 5400) {
              const strength = (1 - distSq / 5400) * Math.min(a.f, b.f);
              ctx.globalAlpha = strength * 0.55;
              ctx.strokeStyle = "#00E5CC";
              ctx.beginPath();
              ctx.moveTo(a.x, a.y);
              ctx.lineTo(b.x, b.y);
              ctx.stroke();
            }
          }
        }
      }

      ctx.globalAlpha = 1;
      ctx.globalCompositeOperation = "source-over";
      pointer.vx *= 0.8;
      pointer.vy *= 0.8;
    }

    function tickHero(now) {
      if (startTime === null) startTime = now;
      elapsed += Math.min(now - startTime, 48);
      startTime = now;
      renderHero(elapsed);
      rafId = window.requestAnimationFrame(tickHero);
    }

    function stopHero() {
      if (rafId !== null) {
        window.cancelAnimationFrame(rafId);
        rafId = null;
      }
      startTime = null;
    }

    function startHero() {
      if (reduceMq.matches || !inView || document.hidden || rafId !== null) return;
      startTime = null;
      rafId = window.requestAnimationFrame(tickHero);
    }

    if (heroEl && !reduceMq.matches) {
      heroEl.addEventListener(
        "pointermove",
        (e) => {
          const rect = heroCanvas.getBoundingClientRect();
          const nxPos = e.clientX - rect.left;
          const nyPos = e.clientY - rect.top;
          if (pointer.active) {
            pointer.vx = Math.max(-24, Math.min(24, nxPos - pointer.x));
            pointer.vy = Math.max(-24, Math.min(24, nyPos - pointer.y));
          }
          pointer.x = nxPos;
          pointer.y = nyPos;
          pointer.nx = (nxPos / rect.width - 0.5) * 2;
          pointer.ny = (nyPos / rect.height - 0.5) * 2;
          pointer.active = true;
        },
        { passive: true }
      );
      heroEl.addEventListener("pointerleave", () => {
        pointer.active = false;
        pointer.nx = 0;
        pointer.ny = 0;
      });
    }

    window.addEventListener("scroll", updateScrollProgress, { passive: true });
    updateScrollProgress();

    if ("IntersectionObserver" in window) {
      const io = new IntersectionObserver(
        (entries) => {
          inView = entries[0] ? entries[0].isIntersecting : true;
          if (inView) startHero();
          else stopHero();
        },
        { threshold: 0.02 }
      );
      io.observe(heroCanvas);
    }

    document.addEventListener("visibilitychange", () => {
      if (document.hidden) stopHero();
      else startHero();
    });

    window.addEventListener("resize", resizeHero, { passive: true });
    resizeHero();
    if (reduceMq.matches) renderHero(0);
    else startHero();
  }

  // =========================================================================
  // 6. Progressive Scroll Reveal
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
