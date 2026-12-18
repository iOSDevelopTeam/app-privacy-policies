// Explicit URLs win. Only the directory entry chooses a preferred language.
(() => {
  const pages = { zh: 'index.html', 'zh-Hant': 'index-zh-hant.html', en: 'index-en.html', ja: 'index-ja.html' };
  const key = 'inkreads-language';
  const current = document.documentElement.lang === 'zh-CN' ? 'zh' : document.documentElement.lang;

  function preferredLanguage() {
    try {
      const saved = localStorage.getItem(key);
      if (Object.hasOwn(pages, saved)) return saved;
    } catch { /* Language links also work without storage. */ }
    for (const tag of navigator.languages || [navigator.language]) {
      if (/^zh-(Hant|TW|HK|MO)\b/i.test(tag)) return 'zh-Hant';
      if (/^zh\b/i.test(tag)) return 'zh';
      if (/^ja\b/i.test(tag)) return 'ja';
      if (/^en\b/i.test(tag)) return 'en';
    }
    return 'zh';
  }

  if (location.pathname.endsWith('/')) {
    const language = preferredLanguage();
    if (language !== current) {
      location.replace(pages[language] + location.search + location.hash);
      return;
    }
  }
  try { localStorage.setItem(key, current); } catch { /* Storage is optional. */ }

  // Keep the section when switching languages, including after in-page navigation.
  function updateLinks() {
    for (const link of document.querySelectorAll('.lang a')) {
      link.hash = location.hash;
    }
  }
  updateLinks();
  window.addEventListener('hashchange', updateLinks);
})();
