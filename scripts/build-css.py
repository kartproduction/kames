#!/usr/bin/env python3
"""Compile the app's styles during the build, so the app does not load the
Tailwind development script (the one that prints "cdn.tailwindcss.com should
not be used in production").

Usage:  python3 scripts/build-css.py www
Run it AFTER index.html has been copied into the folder.

What it does:
  1. reads the Tailwind settings that are inside index.html,
  2. runs the Tailwind command-line tool (v3.4.17, the same version the CDN serves),
  3. saves the result as tailwind.css and points index.html at it.

Safe by design: if anything fails, index.html is left exactly as it was and keeps
working with the development script (scripts/localize.py can then save that
script inside the app).
"""
import os, re, shutil, subprocess, sys, tempfile

VERSION = '3.4.17'


def run_cli(args, cwd):
    npx = shutil.which('npx') or 'npx'
    subprocess.run([npx, '--yes', 'tailwindcss@' + VERSION] + args, cwd=cwd, check=True, timeout=300,
                   shell=(os.name == 'nt'))


def build(folder, run=run_cli):
    folder = os.path.abspath(folder)
    path = os.path.join(folder, 'index.html')
    html = open(path, encoding='utf-8').read()

    cdn = re.search(r'[ \t]*<script[^>]*src="https://cdn\.tailwindcss\.com[^"]*"[^>]*></script>[ \t]*\r?\n?', html)
    # the settings may sit bare, or inside "if (typeof tailwind !== 'undefined') { ... }" (as in index.html)
    cfg = re.search(r'[ \t]*<script>\s*(?:if\s*\(\s*typeof tailwind[^)]*\)\s*\{\s*)?tailwind\.config\s*=\s*(\{.*?\})\s*;?\s*(?:\}\s*)?</script>[ \t]*\r?\n?', html, re.S)
    if not cdn:
        print('build-css: no Tailwind CDN script in index.html, nothing to do')
        return False
    if not cfg:
        print('WARNING build-css: could not find the inline Tailwind settings, left as is')
        return False

    work = tempfile.mkdtemp(prefix='kalm-css-')
    try:
        # settings file: the same settings as in the page, plus where to look for class names
        open(os.path.join(work, 'tailwind.config.js'), 'w', encoding='utf-8').write(
            'const cfg = ' + cfg.group(1) + ';\n'
            'cfg.content = [' + repr(path.replace('\\', '/')) + '];\n'
            'module.exports = cfg;\n')
        open(os.path.join(work, 'input.css'), 'w').write('@tailwind base;\n@tailwind components;\n@tailwind utilities;\n')
        out = os.path.join(work, 'tailwind.css')
        run(['-c', 'tailwind.config.js', '-i', 'input.css', '-o', out, '--minify'], work)
        css = open(out, 'rb').read()
        if len(css) < 5000:
            raise ValueError('compiled CSS looks too small (%d bytes)' % len(css))
        open(os.path.join(folder, 'tailwind.css'), 'wb').write(css)
    except Exception as e:
        print('WARNING build-css: kept the development script:', e)
        return False
    finally:
        shutil.rmtree(work, ignore_errors=True)

    html = html.replace(cfg.group(0), '')
    html = html.replace(cdn.group(0), '  <link rel="stylesheet" href="tailwind.css">\n')
    open(path, 'w', encoding='utf-8').write(html)
    print('build-css: compiled tailwind.css (%d KB), index.html now uses it' % (len(css) // 1024))
    return True


if __name__ == '__main__':
    try:
        build(sys.argv[1] if len(sys.argv) > 1 else 'www')
    except Exception as e:           # never break the build
        print('WARNING build-css skipped:', e)
