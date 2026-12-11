# Builds privacy-policy.html from the game's data/policy_content.gd so the two never drift.
import json, re, html, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
a = s.index('const ALL := ') + len('const ALL := '); b = s.index('\n\n\nstatic func')
data = json.loads(s[a:b])
email = re.search(r'CONTACT_EMAIL := "([^"]+)"', s).group(1)

def md(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'`(.+?)`', r'<code>\1</code>', t)
    t = re.sub(r'\[(.+?)\]\((https?://[^)]+)\)', r'<a href="\2" rel="noopener">\1</a>', t)
    return t

names = {'en': 'English', 'vi': 'Tiếng Việt', 'zh': '中文'}
langs = {'en': 'en', 'vi': 'vi', 'zh': 'zh-Hans'}
tabs, bodies = [], []
for code, d in data.items():
    tabs.append(f'<button role="tab" data-lang="{code}" aria-selected="false">{names[code]}</button>')
    parts = [f'<article class="lang" id="{code}" lang="{langs[code]}">',
             f'<h1>{html.escape(d["title"])}</h1>', f'<p class="date">{html.escape(d["effectiveDate"])}</p>',
             f'<div class="summary"><b>{html.escape(d["summaryTag"])}</b><br>{md(d["summary"])}</div>']
    for sec in d['sections']:
        parts.append(f'<h2>{html.escape(sec["title"])}</h2>')
        for p in sec.get('paragraphs', []):
            parts.append(f'<p>{md(p)}</p>')
        t = sec.get('table')
        if t:
            parts.append('<table><thead><tr>' + ''.join(f'<th>{html.escape(h)}</th>' for h in t['header']) + '</tr></thead><tbody>')
            for r in t['rows']:
                parts.append('<tr>' + ''.join(f'<td>{md(c)}</td>' for c in r) + '</tr>')
            parts.append('</tbody></table>')
    parts.append(f'<h2>{html.escape(d["contactTitle"])}</h2><p>{html.escape(d["contactNote"])} <a href="mailto:{email}">{email}</a></p>')
    parts.append(f'<p class="date" style="margin-top:30px">{html.escape(d["footer"])}</p></article>')
    bodies.append('\n'.join(parts))

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Privacy Policy · Poker Blast</title>
  <meta name="description" content="Privacy policy of the Poker Blast game for Android and iOS.">
  <meta name="theme-color" content="#16423c">
  <link rel="icon" href="favicon.png">
  <link rel="stylesheet" href="assets/site.css">
</head>
<body>
  <!-- Generated from the game's data/policy_content.gd. Edit that file, then rebuild this page. -->
  <header class="top"><div class="wrap">
    <a class="brand" href="./"><img src="assets/img/icon.webp" alt="">Poker Blast</a>
    <nav class="nav"><a href="./">Home</a><a href="privacy-policy.html" aria-current="page">Privacy</a><a href="terms.html">Terms</a><a href="delete.html">Delete data</a></nav>
  </div></header>
  <main class="doc"><div class="wrap">
    <div class="tabs" role="tablist">{''.join(tabs)}</div>
    <div class="paper">
{chr(10).join(bodies)}
    </div>
  </div></main>
  <footer class="site"><div class="wrap"><div>© 2026 Poker Blast</div><div><a href="./">Home</a><a href="terms.html">Terms of Use</a><a href="delete.html">Delete data</a></div></div></footer>
  <script>
    // Language from #en / #vi / #zh, else the browser language, else English.
    const codes = {json.dumps(list(data))};
    function show(code) {{
      if (!codes.includes(code)) code = 'en';
      document.querySelectorAll('.lang').forEach(a => a.classList.toggle('on', a.id === code));
      document.querySelectorAll('.tabs button').forEach(b => b.setAttribute('aria-selected', b.dataset.lang === code));
      document.documentElement.lang = code;
    }}
    document.querySelectorAll('.tabs button').forEach(b => b.addEventListener('click', () => {{ history.replaceState(null, '', '#' + b.dataset.lang); show(b.dataset.lang); }}));
    const fromHash = location.hash.slice(1);
    const fromBrowser = (navigator.language || 'en').slice(0, 2).toLowerCase();
    show(codes.includes(fromHash) ? fromHash : (codes.includes(fromBrowser) ? fromBrowser : 'en'));
  </script>
</body>
</html>
'''
open(out, 'w', encoding='utf-8', newline='\n').write(page)
print('ok', len(page))
