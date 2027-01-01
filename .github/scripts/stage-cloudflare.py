#!/usr/bin/env python3
"""Repackage the checked-out NOTAT commit into a fresh Cloudflare deploy directory."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tarfile

MEDIA = {'.jpg', '.webp', '.png', '.woff2', '.ttf', '.pdf'}
ROOT_TYPES = MEDIA | {'.html', '.txt', '.xml', '.json', '.svg', '.ico'}
PRIVATE_DIRS = {'src', 'data', 'data_en', 'worker', 'node_modules'}
ROOT_FILES = {'_headers', '540a7d405e126c51d324716c190e79bb.txt', 'robots.txt', 'llms.txt', 'sitemap.xml', 'favicon.ico', 'favicon.svg', 'apple-touch-icon.png', 'icon-192.png', *(f'search-{x}.json' for x in ('ar', 'en', 'es', 'fr'))}
DRAFTS = {'lexicon-draft.html', 'en/lexicon-draft.html'}
RUNTIME = {'assets/search.js', 'assets/share.js', 'assets/data/notat-oud-index-2026-12-20.csv'}
REQUIRED = {'index.html', 'en/index.html', 'fr/index.html', 'es/index.html', 'lisan/index.html', 'lexicon/kadi.html', 'worker/index.js', *ROOT_FILES, *RUNTIME}


def should_copy(name):
    p = PurePosixPath(name)
    if any(part.startswith('.') for part in p.parts) or name in DRAFTS:
        return False
    if len(p.parts) == 1:
        return p.suffix in ROOT_TYPES or name in ROOT_FILES
    if p.parts[0] in PRIVATE_DIRS:
        return False
    if p.parts[0] == 'assets':
        return True
    return p.suffix == '.html'


def write_new(root, name, content):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('xb') as handle:
        handle.write(content)


def add_share(html, tag):
    """Put the share button on a page (founder's decision, 29 Dec 2026: every new or edited page). Redirect pages are skipped."""
    if b'http-equiv="refresh"' in html or b'/assets/share.js' in html or b'</head>' not in html:
        return html
    return html.replace(b'</head>', tag + b'</head>', 1)


def main():
    repo = Path(__file__).resolve().parents[2]
    out = Path(sys.argv[1]).resolve()
    commit = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'], text=True).strip()
    data = subprocess.check_output(['git', '-C', str(repo), 'archive', '--format=tar', commit])
    if out.exists():
        raise SystemExit('Refusing to reuse an existing output directory.')
    out.mkdir(parents=True)
    copied, shared = set(), 0
    share = subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:assets/share.js'])
    tag = f'<script defer src="/assets/share.js?v={hashlib.sha256(share).hexdigest()[:8]}"></script>'.encode()
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:') as archive:
        for member in archive:
            if member.isdir():
                continue
            path = PurePosixPath(member.name)
            if not member.isfile() or path.is_absolute() or '..' in path.parts:
                raise ValueError('Archive has a non-regular or unsafe member.')
            name = str(path)
            if name == 'worker/index.js' or should_copy(name):
                target = name if name == 'worker/index.js' else f'public/{name}'
                content = archive.extractfile(member).read()
                if name.endswith('.html'):
                    content = add_share(content, tag)
                    shared += b'/assets/share.js' in content
                write_new(out, target, content)
                copied.add(name)
    missing = REQUIRED - copied
    if missing:
        raise SystemExit(f'Required assets missing: {sorted(missing)}')
    print(f'share button on {shared} of {sum(n.endswith(".html") for n in copied)} pages')
    config = dict(name='notat-site', main='worker/index.js', compatibility_date='2026-12-17', workers_dev=True, preview_urls=False, assets={'directory': './public', 'binding': 'ASSETS', 'html_handling': 'none', 'not_found_handling': 'none', 'run_worker_first': ['/lexicon/*.html', '/en/lexicon/*.html', '/fr/lexicon/*.html', '/es/lexicon/*.html']})
    write_new(out, 'wrangler.jsonc', (json.dumps(config, indent=2) + '\n').encode())
    write_new(out, 'public-files.txt', ('\n'.join(sorted(copied - {'worker/index.js'})) + '\n').encode())
    print(f'{len(copied) - 1} allowlisted public-tree files from commit {commit}. Version/preview URLs explicitly disabled.')


if __name__ == '__main__':
    main()
