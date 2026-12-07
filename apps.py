"""Accesos a las apps desde eyver.my/<ruta>.

Uso: python apps.py   (lee apps.json)
- Crea <ruta>/index.html, que redirige a la app y conserva la ruta y la consulta (eyver.my/goodlift/x?y -> app/x?y).
- Pone los enlaces en el pie de index.html, entre <!-- apps --> y <!-- /apps -->, y copia index.html a 404.html y a las secciones.
"""
import json, re
from html import escape
from pathlib import Path

RAIZ = Path(__file__).parent
SECCIONES = ['404.html', 'about', 'certificates', 'contact', 'education', 'experience', 'skills']


def redireccion(app):
    url = app['url'].rstrip('/') + '/'
    u, n = escape(url), escape(app['nombre'])
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>{n}</title>
<meta name="robots" content="noindex"><link rel="canonical" href="{u}">
<meta http-equiv="refresh" content="0; url={u}">
<script>location.replace({json.dumps(url)} + location.pathname.split('/').slice(2).join('/') + location.search + location.hash)</script>
</head><body><a href="{u}">{n}</a></body></html>
'''


def main():
    apps = json.loads((RAIZ / 'apps.json').read_text(encoding='utf-8'))
    for a in apps:
        assert re.fullmatch(r'[a-z0-9-]+', a['ruta']) and a['ruta'] not in SECCIONES + ['assets'], a['ruta']
        assert a['url'].startswith('https://'), a['url']
        d = RAIZ / a['ruta']
        d.mkdir(exist_ok=True)
        (d / 'index.html').write_text(redireccion(a), encoding='utf-8', newline='\n')
    enlaces = ''.join(f'\n  <a class="red" href="/{a["ruta"]}">{escape(a["nombre"])} ↗</a>' for a in apps)
    idx = RAIZ / 'index.html'
    html = idx.read_text(encoding='utf-8')
    if '<!-- apps -->' not in html:
        html = html.replace('<footer class="footer">', '<footer class="footer"><!-- apps --><!-- /apps -->', 1)
    html = re.sub(r'<!-- apps -->.*?<!-- /apps -->', lambda _: f'<!-- apps -->{enlaces}\n  <!-- /apps -->', html, flags=re.S)
    idx.write_text(html, encoding='utf-8', newline='\n')
    for s in SECCIONES:
        destino = RAIZ / s if s.endswith('.html') else RAIZ / s / 'index.html'
        destino.write_text(html, encoding='utf-8', newline='\n')
    print(len(apps), 'apps')


if __name__ == '__main__':
    main()
