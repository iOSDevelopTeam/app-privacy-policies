/**
 * JustDo iOS Compliance & App Directory Registry (justdoios.top)
 * Adding a new app here automatically appends it to the Support & Privacy Hub.
 */
(() => {
  const APPS = [
    {
      id: "inkreads",
      name: { en: "InkReads", zh: "墨读 InkReads" },
      platforms: "iPhone & iPad · v2.1.0",
      icon: "/InkReads/assets/app-icon.png",
      links: [
        {
          label: { en: "Official Site", zh: "产品官网" },
          hrefEn: "/InkReads/index-en.html",
          hrefZh: "/InkReads/",
        },
        {
          label: { en: "App Store", zh: "App Store" },
          hrefEn: "https://apps.apple.com/cn/app/id6743938509",
          hrefZh: "https://apps.apple.com/cn/app/id6743938509",
          external: true,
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
      name: { en: "Hanlo", zh: "Hanlo" },
      platforms: "iPhone · Free v1",
      icon: "/hanlo/assets/brand/apple-touch-icon.png",
      links: [
        {
          label: { en: "Official Site", zh: "产品官网" },
          hrefEn: "/hanlo/",
          hrefZh: "/hanlo/",
        },
        {
          label: { en: "App Store", zh: "App Store" },
          hrefEn: "https://apps.apple.com/app/id6837873922",
          hrefZh: "https://apps.apple.com/app/id6837873922",
          external: true,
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

  const root = document.getElementById("policies-root");
  if (!root) return;

  const frag = document.createDocumentFragment();
  APPS.forEach((app) => {
    const row = el("div", "policy-row", { "data-reveal": "" });

    const left = el("div", "policy-app");
    left.appendChild(
      el("img", null, {
        src: app.icon,
        alt: "",
        width: "38",
        height: "38",
        loading: "lazy",
      })
    );
    const meta = el("div");
    const strong = el("strong");
    strong.appendChild(biSpan(app.name));
    const sub = el("span");
    sub.textContent = app.platforms;
    meta.appendChild(strong);
    meta.appendChild(sub);
    left.appendChild(meta);

    const right = el("div", "policy-links");
    app.links.forEach((item) => {
      const attrs = {
        href: item.hrefEn,
        "data-href-en": item.hrefEn,
        "data-href-zh": item.hrefZh,
      };
      if (item.external) {
        attrs.target = "_blank";
        attrs.rel = "noopener noreferrer";
      }
      const a = el("a", null, attrs);
      a.appendChild(biSpan(item.label));
      right.appendChild(a);
    });

    row.appendChild(left);
    row.appendChild(right);
    frag.appendChild(row);
  });

  root.innerHTML = "";
  root.appendChild(frag);
})();
