/**
 * JustDo iOS App Registry (justdoios.top)
 * Add any new iOS app here to automatically update both the Showcase and Privacy/Support Hub.
 */
(() => {
  const APPS = [
    {
      id: "inkreads",
      index: "01",
      themeClass: "app-visual-inkreads",
      status: { en: "Live · v2.1.0", zh: "已上架 · v2.1.0" },
      platforms: "iPhone & iPad",
      icon: "/InkReads/assets/app-icon.png",
      name: { en: "InkReads", zh: "墨读 InkReads" },
      tagline: {
        en: "Keep what moves you from every book, stored privately on your device.",
        zh: "让读过的，留在生活里。离线读书笔记与书摘卡片应用。",
      },
      summary: {
        en: "Read PDF, EPUB, TXT, HTML, and Markdown on iPhone and iPad. Highlight lines, write thoughts, craft paper-ink quote cards, and organize cross-book notebooks—100% local with zero account required.",
        zh: "在 iPhone 与 iPad 上阅读 PDF、EPUB、TXT、HTML 与 Markdown。随时摘录金句、写下想法、排成纸墨书摘卡片或编成跨书主题笔记册——全部保存在本机，无需注册。",
      },
      chips: [
        { en: "PDF / EPUB / MD", zh: "PDF / EPUB / MD" },
        { en: "100% On-Device", zh: "100% 本地存储" },
        { en: "Quote Cards", zh: "书摘卡片" },
      ],
      visualType: "phones",
      shots: {
        primary: {
          en: "/InkReads/assets/home-en.webp",
          zh: "/InkReads/assets/home-zh.webp",
          altEn: "InkReads iOS reading library screen",
          altZh: "墨读 InkReads iPhone 书架与阅读界面",
        },
        secondary: {
          en: "/InkReads/assets/card-ink-en.webp",
          zh: "/InkReads/assets/card-ink-zh.webp",
          altEn: "InkReads quote card preview",
          altZh: "墨读 InkReads 书摘卡片预览",
        },
      },
      appStoreUrl: "https://apps.apple.com/cn/app/id6743938509",
      siteUrl: { en: "/InkReads/index-en.html", zh: "/InkReads/" },
      links: [
        {
          label: { en: "Official Site", zh: "产品官网" },
          hrefEn: "/InkReads/index-en.html",
          hrefZh: "/InkReads/",
        },
        {
          label: { en: "Support", zh: "使用帮助" },
          hrefEn: "/InkReads/support-en.html",
          hrefZh: "/InkReads/support.html",
        },
        {
          label: { en: "Privacy Policy", zh: "隐私政策" },
          hrefEn: "/InkReads/privacy-policy-en.html",
          hrefZh: "/InkReads/privacy-policy.html",
        },
        {
          label: { en: "Terms of Use", zh: "使用条款" },
          hrefEn: "/InkReads/terms-of-use-en.html",
          hrefZh: "/InkReads/terms-of-use.html",
        },
      ],
    },
    {
      id: "hanlo",
      index: "02",
      themeClass: "app-visual-hanlo",
      status: { en: "Live · Free v1", zh: "已上架 · 免费版" },
      platforms: "iPhone",
      icon: "/hanlo/assets/brand/apple-touch-icon.png",
      name: { en: "Hanlo", zh: "Hanlo" },
      tagline: {
        en: "Speak Mandarin from day one—calm, structured, and 100% offline.",
        zh: "面向全球学习者的离线中文入门应用，从第一天就能开口说。",
      },
      summary: {
        en: "Built for beginners and travelers: live Tone Lab pitch curves, tactile grammar blocks, 485 stroke-guided Hanzi, bundled native audio, and 12 real-life micro-lessons with no account required.",
        zh: "内置实时声调曲线实验室（Tone Lab）、积木式语法拆解、485 个笔顺引导汉字、离线原声音频与 12 节真实生活微课程，无需登录即可随时学习。",
      },
      chips: [
        { en: "Live Tone Lab", zh: "实时声调曲线" },
        { en: "485 Hanzi", zh: "485 笔顺汉字" },
        { en: "100% Offline", zh: "完全离线" },
      ],
      visualType: "artwork",
      artwork: {
        src: "/hanlo/assets/brand/og-hanlo.jpg",
        altEn: "Hanlo offline Mandarin learning app overview",
        altZh: "Hanlo 离线中文学习应用视觉概览",
      },
      appStoreUrl: "https://apps.apple.com/app/id6837873922",
      siteUrl: { en: "/hanlo/", zh: "/hanlo/" },
      links: [
        {
          label: { en: "Official Site", zh: "产品官网" },
          hrefEn: "/hanlo/",
          hrefZh: "/hanlo/",
        },
        {
          label: { en: "Support", zh: "技术支持" },
          hrefEn: "/hanlo/support.html",
          hrefZh: "/hanlo/support.html",
        },
        {
          label: { en: "Privacy Policy", zh: "隐私政策" },
          hrefEn: "/hanlo/privacy.html",
          hrefZh: "/hanlo/privacy.html",
        },
      ],
    },
  ];

  window.JUSTDOIOS_APPS = APPS;

  function el(tag, className, attrs) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (attrs) {
      Object.keys(attrs).forEach((k) => {
        if (attrs[k] !== null && attrs[k] !== undefined) {
          node.setAttribute(k, attrs[k]);
        }
      });
    }
    return node;
  }

  function biSpan(copy) {
    const frag = document.createDocumentFragment();
    const en = el("span", null, { "data-en": "" });
    en.textContent = copy.en;
    const zh = el("span", null, { "data-zh": "" });
    zh.textContent = copy.zh;
    frag.appendChild(en);
    frag.appendChild(zh);
    return frag;
  }

  function arrowSvg() {
    const svgNS = "http://www.w3.org/2000/svg";
    const svg = document.createElementNS(svgNS, "svg");
    svg.setAttribute("class", "link-arrow");
    svg.setAttribute("viewBox", "0 0 16 16");
    svg.setAttribute("fill", "none");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("focusable", "false");
    const path = document.createElementNS(svgNS, "path");
    path.setAttribute("d", "M3.5 8h9m0 0L8.75 4.25M12.5 8l-3.75 3.75");
    path.setAttribute("stroke", "currentColor");
    path.setAttribute("stroke-width", "1.5");
    path.setAttribute("stroke-linecap", "round");
    path.setAttribute("stroke-linejoin", "round");
    svg.appendChild(path);
    return svg;
  }

  function buildShowcase(app, idx) {
    const reverse = idx % 2 === 1 ? " app-showcase-reverse" : "";
    const article = el("article", "app-showcase" + reverse, {
      id: "app-" + app.id,
      "data-reveal": "",
    });

    // Visual Column
    const visual = el("div", "app-visual " + (app.themeClass || ""));
    const badge = el("span", "app-index-badge", { "aria-hidden": "true" });
    badge.textContent = app.index;
    visual.appendChild(badge);

    if (app.visualType === "phones" && app.shots) {
      const comp = el("div", "device-composition");
      const img1 = el("img", "device-shot-primary", {
        src: app.shots.primary.en,
        alt: app.shots.primary.altEn,
        "data-src-en": app.shots.primary.en,
        "data-src-zh": app.shots.primary.zh,
        "data-alt-en": app.shots.primary.altEn,
        "data-alt-zh": app.shots.primary.altZh,
        loading: "lazy",
        decoding: "async",
      });
      const img2 = el("img", "device-shot-secondary", {
        src: app.shots.secondary.en,
        alt: app.shots.secondary.altEn,
        "data-src-en": app.shots.secondary.en,
        "data-src-zh": app.shots.secondary.zh,
        "data-alt-en": app.shots.secondary.altEn,
        "data-alt-zh": app.shots.secondary.altZh,
        loading: "lazy",
        decoding: "async",
      });
      comp.appendChild(img1);
      comp.appendChild(img2);
      visual.appendChild(comp);
    } else if (app.artwork) {
      const frame = el("div", "artwork-frame");
      const img = el("img", null, {
        src: app.artwork.src,
        alt: app.artwork.altEn,
        "data-alt-en": app.artwork.altEn,
        "data-alt-zh": app.artwork.altZh,
        loading: "lazy",
        decoding: "async",
      });
      frame.appendChild(img);
      visual.appendChild(frame);
    }

    article.appendChild(visual);

    // Content Column
    const panel = el("div", "app-panel");
    const body = el("div");

    const identity = el("div", "app-identity");
    const icon = el("img", "app-icon-img", {
      src: app.icon,
      alt: "",
      width: "56",
      height: "56",
      loading: "lazy",
    });
    const titleWrap = el("div");
    const meta = el("div", "app-meta-line");
    const status = el("span", "status-live");
    status.appendChild(biSpan(app.status));
    meta.appendChild(status);
    const sep = el("span", null, { "aria-hidden": "true" });
    sep.textContent = "/";
    meta.appendChild(sep);
    const plat = el("span");
    plat.textContent = app.platforms;
    meta.appendChild(plat);

    const name = el("h3", "app-name");
    name.appendChild(biSpan(app.name));
    titleWrap.appendChild(meta);
    titleWrap.appendChild(name);

    identity.appendChild(icon);
    identity.appendChild(titleWrap);
    body.appendChild(identity);

    const tagline = el("p", "app-tagline");
    tagline.appendChild(biSpan(app.tagline));
    body.appendChild(tagline);

    const summary = el("p", "app-summary");
    summary.appendChild(biSpan(app.summary));
    body.appendChild(summary);

    if (app.chips && app.chips.length) {
      const chipsWrap = el("div", "app-highlights");
      app.chips.forEach((c) => {
        const chip = el("span", "app-chip");
        chip.appendChild(biSpan(c));
        chipsWrap.appendChild(chip);
      });
      body.appendChild(chipsWrap);
    }

    panel.appendChild(body);

    // Footer Actions
    const foot = el("div", "app-panel-foot");
    const ctas = el("div", "cta-row");

    if (app.appStoreUrl) {
      const storeBtn = el("a", "btn btn-primary", {
        href: app.appStoreUrl,
        target: "_blank",
        rel: "noopener noreferrer",
        "data-magnetic": "",
      });
      storeBtn.appendChild(biSpan({ en: "App Store", zh: "前往 App Store" }));
      storeBtn.appendChild(arrowSvg());
      ctas.appendChild(storeBtn);
    }

    if (app.siteUrl) {
      const siteBtn = el("a", "btn btn-outline", {
        href: app.siteUrl.en,
        "data-href-en": app.siteUrl.en,
        "data-href-zh": app.siteUrl.zh,
      });
      siteBtn.appendChild(biSpan({ en: "Visit Website", zh: "访问产品官网" }));
      ctas.appendChild(siteBtn);
    }

    foot.appendChild(ctas);

    const subLinks = el("div", "app-compliance-links");
    (app.links || []).slice(1).forEach((item) => {
      const a = el("a", null, {
        href: item.hrefEn,
        "data-href-en": item.hrefEn,
        "data-href-zh": item.hrefZh,
      });
      a.appendChild(biSpan(item.label));
      subLinks.appendChild(a);
    });
    foot.appendChild(subLinks);

    panel.appendChild(foot);
    article.appendChild(panel);
    return article;
  }

  function buildPolicyRow(app) {
    const row = el("div", "policy-row", { "data-reveal": "" });

    const left = el("div", "policy-app-title");
    const icon = el("img", null, {
      src: app.icon,
      alt: "",
      width: "36",
      height: "36",
      loading: "lazy",
    });
    const text = el("div");
    const strong = el("strong");
    strong.appendChild(biSpan(app.name));
    const sub = el("span");
    sub.textContent = app.platforms;
    text.appendChild(strong);
    text.appendChild(sub);
    left.appendChild(icon);
    left.appendChild(text);

    const right = el("div", "policy-links");
    (app.links || []).forEach((item) => {
      const a = el("a", null, {
        href: item.hrefEn,
        "data-href-en": item.hrefEn,
        "data-href-zh": item.hrefZh,
      });
      a.appendChild(biSpan(item.label));
      a.appendChild(arrowSvg());
      right.appendChild(a);
    });

    row.appendChild(left);
    row.appendChild(right);
    return row;
  }

  function render() {
    const appsRoot = document.getElementById("apps-root");
    if (appsRoot) {
      const frag = document.createDocumentFragment();
      APPS.forEach((app, idx) => frag.appendChild(buildShowcase(app, idx)));
      appsRoot.innerHTML = "";
      appsRoot.appendChild(frag);
    }

    const policiesRoot = document.getElementById("policies-root");
    if (policiesRoot) {
      const frag = document.createDocumentFragment();
      APPS.forEach((app) => frag.appendChild(buildPolicyRow(app)));
      policiesRoot.innerHTML = "";
      policiesRoot.appendChild(frag);
    }
  }

  render();
})();
