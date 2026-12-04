# 利用規約・プライバシーポリシーをアプリの中で読めるように、公開ページ(terms.html / privacy.html)から文章を取り出して
# Unity の Resources/Legal/*.json に書き出す。ページを直したら、これも実行する: python3 tools/legal_export.py
import html, json, os, re
D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.expanduser('~/UnityProjects/Hoobukuro/Assets/Resources/Legal')

def plain(s):
    # <a href="x">y</a> → y (メールやURLが文字と違うときは、うしろに出す)
    def a(m):
        href, txt = m.group(1), re.sub('<[^>]+>', '', m.group(2))
        url = href[7:] if href.startswith('mailto:') else href
        return txt if url == txt else f'{txt} ({url})'
    s = re.sub(r'<a href="([^"]+)">(.*?)</a>', a, s)
    return html.unescape(re.sub('<[^>]+>', '', s)).strip()

for name in ('terms', 'privacy'):
    src = open(os.path.join(D, name + '.html'), encoding='utf-8').read()
    secs = []
    for sid, body in re.findall(r'<section id="(\w+)">(.*?)</section>', src, re.S):
        title = plain(re.search(r'<h1>(.*?)</h1>', body, re.S).group(1))
        upd = plain(re.search(r'</h1>\s*<p>(.*?)</p>', body, re.S).group(1))
        items = []
        for h, rest in re.findall(r'<h2>(.*?)</h2>(.*?)(?=<h2>|$)', body, re.S):
            ps = [plain(p) for p in re.findall(r'<p>(.*?)</p>', rest, re.S)]
            items.append({'h': plain(h), 'b': '\n'.join(p for p in ps if p)})
        secs.append({'id': sid, 'title': title, 'upd': upd, 'items': items})
    json.dump({'secs': secs}, open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(name, [(s['id'], len(s['items'])) for s in secs])
