#!/usr/bin/env python3
"""Repackage the checked-out NOTAT commit into a fresh Cloudflare deploy directory."""
import hashlib
import re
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
RUNTIME = {'assets/search.js', 'assets/share.js', 'assets/community.js', 'assets/review.js', 'review.html', 'assets/data/notat-oud-index-2026-12-20.csv'}
WORKER = {'worker/index.js', 'worker/community.js'}
# Public ids, not secrets. Empty = the comments section stays off every page.
D1_ID = '68c1ff2a-2740-4635-bb36-54274d4d149a'
GOOGLE_CLIENT_ID = '105073243940-esquuu1uduc7od3hk9h7qd1tg6rqp7lr.apps.googleusercontent.com'
APPLE_CLIENT_ID = ''
REQUIRED = {'index.html', 'en/index.html', 'fr/index.html', 'es/index.html', 'lisan/index.html', 'lexicon/kadi.html', *WORKER, *ROOT_FILES, *RUNTIME}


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


def add_talk(name, html, tag):
    """Comments and contributions on the lexicon pages (founder's decision, 1 Jan 2027)."""
    parts = PurePosixPath(name).parts
    parts = parts[1:] if parts[0] in ('en', 'fr', 'es') else parts
    lexicon = parts == ('lexicon.html',) or (len(parts) == 2 and parts[0] == 'lexicon')
    if not (D1_ID and GOOGLE_CLIENT_ID and lexicon) or b'http-equiv="refresh"' in html or b'</head>' not in html:
        return html
    return html.replace(b'</head>', tag + b'</head>', 1)


def privacy(name, html):
    """Until Apple sign-in is open, the privacy text does not mention it."""
    if APPLE_CLIENT_ID or PurePosixPath(name).name != 'editorial.html':
        return html
    html = re.sub(rb'<p data-apple>.*?</p>\n?', b'', html, flags=re.S)
    return re.sub('(<h3 id="members">.*?)Google (?:أو|or|ou|o) Apple'.encode(), rb'\1Google', html, count=1, flags=re.S)


def main():
    repo = Path(__file__).resolve().parents[2]
    out = Path(sys.argv[1]).resolve()
    commit = subprocess.check_output(['git', '-C', str(repo), 'rev-parse', 'HEAD'], text=True).strip()
    data = subprocess.check_output(['git', '-C', str(repo), 'archive', '--format=tar', commit])
    if out.exists():
        raise SystemExit('Refusing to reuse an existing output directory.')
    out.mkdir(parents=True)
    copied, shared = set(), 0
    if D1_ID:  # accounts may not open before visitors can read how their data is kept
        for page in ('editorial.html', 'en/editorial.html', 'fr/editorial.html', 'es/editorial.html'):
            if b'id="members"' not in subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:{page}']):
                raise SystemExit(f'{page}: the privacy text for members is missing. Comments stay off.')
    share = subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:assets/share.js'])
    tag = f'<script defer src="/assets/share.js?v={hashlib.sha256(share).hexdigest()[:8]}"></script>'.encode()
    talk = subprocess.check_output(['git', '-C', str(repo), 'show', f'{commit}:assets/community.js'])
    talk_tag = f'<script defer src="/assets/community.js?v={hashlib.sha256(talk).hexdigest()[:8]}"></script>'.encode()
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:') as archive:
        for member in archive:
            if member.isdir():
                continue
            path = PurePosixPath(member.name)
            if not member.isfile() or path.is_absolute() or '..' in path.parts:
                raise ValueError('Archive has a non-regular or unsafe member.')
            name = str(path)
            if name in WORKER or should_copy(name):
                target = name if name in WORKER else f'public/{name}'
                content = archive.extractfile(member).read()
                if name.endswith('.html'):
                    if name != 'review.html':
                        content = add_share(content, tag)
                    content = privacy(name, add_talk(name, content, talk_tag))
                    shared += b'/assets/share.js' in content
                write_new(out, target, content)
                copied.add(name)
    missing = REQUIRED - copied
    if missing:
        raise SystemExit(f'Required assets missing: {sorted(missing)}')
    print(f'share button on {shared} of {sum(n.endswith(".html") for n in copied)} pages')
    config = dict(name='notat-site', main='worker/index.js', compatibility_date='2026-12-17', workers_dev=True, preview_urls=False, assets={'directory': './public', 'binding': 'ASSETS', 'html_handling': 'none', 'not_found_handling': 'none', 'run_worker_first': ['/lexicon/*.html', '/en/lexicon/*.html', '/fr/lexicon/*.html', '/es/lexicon/*.html']})
    if D1_ID:
        config['d1_databases'] = [dict(binding='DB', database_name='notat-community', database_id=D1_ID)]
        config['triggers'] = dict(crons=['30 5 * * *'])  # 8:30 in Riyadh
        config['send_email'] = [dict(name='EMAIL')]
        config['vars'] = dict(GOOGLE_CLIENT_ID=GOOGLE_CLIENT_ID, APPLE_CLIENT_ID=APPLE_CLIENT_ID)
    write_new(out, 'wrangler.jsonc', (json.dumps(config, indent=2) + '\n').encode())
    write_new(out, 'public-files.txt', ('\n'.join(sorted(copied - WORKER)) + '\n').encode())
    print(f'{len(copied - WORKER)} allowlisted public-tree files from commit {commit}. Version/preview URLs explicitly disabled.')


if __name__ == '__main__':
    main()
