// Language tabs for the document pages: #en / #vi / #zh, else the browser language, else English.
(function () {
  const codes = Array.from(document.querySelectorAll('.lang')).map(a => a.id);
  function show(code) {
    if (!codes.includes(code)) code = 'en';
    document.querySelectorAll('.lang').forEach(a => a.classList.toggle('on', a.id === code));
    document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-selected', b.dataset.lang === code));
    document.documentElement.lang = code;
  }
  document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => {
    history.replaceState(null, '', '#' + b.dataset.lang);
    show(b.dataset.lang);
  }));
  const fromHash = location.hash.slice(1);
  const fromBrowser = (navigator.language || 'en').slice(0, 2).toLowerCase();
  show(codes.includes(fromHash) ? fromHash : (codes.includes(fromBrowser) ? fromBrowser : 'en'));
})();
