#!/usr/bin/env python3
"""Make the app work without internet inside the Android and Windows apps.

The page loads Tailwind, Google Fonts and Phosphor icons from the internet. This
script, run during the build, downloads them into the app folder and points
index.html at the local copies.

Usage:  python3 scripts/localize.py www
Safe by design: if any download fails, that part is left exactly as it was
(the app then still works with internet, like the website).
"""
import hashlib, os, re, sys, urllib.request
from urllib.parse import urljoin

TAILWIND = 'https://cdn.tailwindcss.com/3.4.17'
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')   # makes Google send woff2 files
KEEP = {'latin', 'latin-ext', 'devanagari'}               # the scripts Kames uses
WEIGHTS = {'ph': 'regular', 'ph-bold': 'bold', 'ph-fill': 'fill', 'ph-light': 'light',
           'ph-thin': 'thin', 'ph-duotone': 'duotone'}


def get(url):
    """Returns (bytes, final_url). unpkg redirects to the exact version, which we need."""
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.geturl()


def tailwind_part(html, folder, fetch, tailwind, done):
    tag = re.search(r'<script[^>]*src="https://cdn\.tailwindcss\.com[^"]*"[^>]*></script>', html)
    if not tag:
        return html
    try:
        js = fetch(tailwind)[0]
        if len(js) < 10000:
            raise ValueError('tailwind download looks too small')
        open(os.path.join(folder, 'tailwind.js'), 'wb').write(js)
        html = html.replace(tag.group(0), '<script src="tailwind.js"></script>')
        done.append('tailwind')
    except Exception as e:
        print('WARNING tailwind left online:', e)
    return html


def fonts_part(html, folder, fetch, done):
    link = re.search(r'<link[^>]*href="(https://fonts\.googleapis\.com/css2[^"]*)"[^>]*>', html)
    if not link:
        return html
    try:
        css = fetch(link.group(1))[0].decode('utf-8')
        blocks = re.findall(r'(/\*\s*([\w-]+)\s*\*/\s*@font-face\s*\{.*?\})', css, re.S)
        if not blocks:
            raise ValueError('no @font-face blocks found')
        os.makedirs(os.path.join(folder, 'fonts'), exist_ok=True)
        out, n = [], 0
        for block, subset in blocks:
            if subset not in KEEP:
                continue
            m = re.search(r'url\((https://[^)]+)\)', block)
            if not m:
                continue
            data = fetch(m.group(1))[0]
            name = hashlib.sha1(m.group(1).encode()).hexdigest()[:12] + '.woff2'
            open(os.path.join(folder, 'fonts', name), 'wb').write(data)
            out.append(block.replace(m.group(1), 'fonts/' + name))
            n += 1
        if not n:
            raise ValueError('no font files kept')
        open(os.path.join(folder, 'fonts.css'), 'w', encoding='utf-8').write('\n'.join(out))
        html = html.replace(link.group(0), '<link href="fonts.css" rel="stylesheet">')
        html = re.sub(r'\s*<link rel="preconnect" href="https://fonts\.(googleapis|gstatic)\.com"[^>]*>', '', html)
        done.append('fonts (%d files)' % n)
    except Exception as e:
        print('WARNING fonts left online:', e)
    return html


def phosphor_part(html, folder, fetch, done):
    """Phosphor icons: save the style sheets of the weights the page uses, and their fonts."""
    tag = re.search(r'<script[^>]*src="(https://unpkg\.com/@phosphor-icons/web[^"]*)"[^>]*></script>', html)
    if not tag:
        return html
    try:
        _, final = fetch(tag.group(1))
        ver = re.search(r'@phosphor-icons/web@(\d+\.\d+\.\d+)', final)
        if not ver:
            raise ValueError('could not find the Phosphor version')
        used = sorted({WEIGHTS[c] for c in re.findall(r'\b(ph(?:-bold|-fill|-light|-thin|-duotone)?)\b(?=[ "\'])', html) if c in WEIGHTS})
        if not used:
            raise ValueError('no Phosphor classes found')
        os.makedirs(os.path.join(folder, 'phosphor'), exist_ok=True)
        css_all, nfiles = [], 0
        for w in used:
            css_url = 'https://unpkg.com/@phosphor-icons/web@%s/src/%s/style.css' % (ver.group(1), w)
            css = fetch(css_url)[0].decode('utf-8')
            def font_block(m):
                nonlocal nfiles
                block = m.group(0)
                woff2 = re.search(r'url\(["\']?([^)"\']+?\.woff2)[^)]*\)', block)
                if not woff2:
                    raise ValueError('no woff2 in font-face for ' + w)
                data = fetch(urljoin(css_url, woff2.group(1)))[0]
                name = '%s-%s' % (w, os.path.basename(woff2.group(1)))
                open(os.path.join(folder, 'phosphor', name), 'wb').write(data)
                nfiles += 1
                block = re.sub(r'src:[^;]*;', '', block)
                return block[:-1] + 'src: url("phosphor/%s") format("woff2");}' % name
            css = re.sub(r'@font-face\s*\{.*?\}', font_block, css, flags=re.S)
            css_all.append(css)
        open(os.path.join(folder, 'phosphor.css'), 'w', encoding='utf-8').write('\n'.join(css_all))
        html = html.replace(tag.group(0), '<link rel="stylesheet" href="phosphor.css">')
        done.append('phosphor icons (%s)' % ', '.join(used))
    except Exception as e:
        print('WARNING phosphor icons left online:', e)
    return html


def localize(folder, fetch=get, tailwind=TAILWIND):
    path = os.path.join(folder, 'index.html')
    html = open(path, encoding='utf-8').read()
    done = []
    html = tailwind_part(html, folder, fetch, tailwind, done)
    html = fonts_part(html, folder, fetch, done)
    html = phosphor_part(html, folder, fetch, done)
    open(path, 'w', encoding='utf-8').write(html)
    # Keshey, Chungi and Khuru are stored as text inside index.html: give them the local Tailwind too
    old = '\\u003cscript src=\\"https://cdn.tailwindcss.com\\">'
    if old in html:
        try:
            js = fetch(tailwind)[0]
            if len(js) < 10000:
                raise ValueError('tailwind download looks too small')
            open(os.path.join(folder, 'tailwind.js'), 'wb').write(js)
            page = open(path, encoding='utf-8').read()
            open(path, 'w', encoding='utf-8').write(page.replace(old, '\\u003cscript src=\\"tailwind.js\\">'))
            done.append('tailwind for the built-in pages')
        except Exception as e:
            print('WARNING game pages left online:', e)
    print('localized:', ', '.join(done) if done else 'nothing')
    return done


if __name__ == '__main__':
    try:
        localize(sys.argv[1] if len(sys.argv) > 1 else 'www')
    except Exception as e:           # never break the build
        print('WARNING localize skipped:', e)
