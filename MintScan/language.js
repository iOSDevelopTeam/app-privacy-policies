// Remember the selected language; explicit page URLs always take precedence.
(() => {
  const homeByLang = {
    zh: "index.html",
    "zh-Hans": "index.html",
    "zh-CN": "index.html",
    "zh-Hant": "index-zh-Hant.html",
    en: "index-en.html",
    ja: "index-ja.html",
    ko: "index-ko.html",
    de: "index-de.html",
    fr: "index-fr.html",
    es: "index-es.html",
    "pt-BR": "index-pt-BR.html",
  };
  const lang = document.documentElement.lang;
  const stored = lang === "zh-CN" || lang === "zh-Hans" ? "zh-Hans" : lang;
  try {
    const path = location.pathname;
    const onRoot = /\/MintScan\/?$/.test(path);
    const saved = localStorage.getItem("mintscan-language");
    const target = saved && homeByLang[saved];
    if (onRoot && target && target !== "index.html") {
      location.replace(target + location.search + location.hash);
      return;
    }
    localStorage.setItem("mintscan-language", stored);
  } catch {
    // Storage may be blocked in private browsing; ordinary language links still work.
  }
})();
