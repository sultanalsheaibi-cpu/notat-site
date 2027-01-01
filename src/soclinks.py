"""Last check of a build: Notat's own account links are the same, and right, on every page in every language.
Why: until 1 Jan 2027 the English dictionary turned the LinkedIn address into Notat-notat, a page that does not exist, on 903 pages.
Stops the build (exit 1) and lists the pages. Usage: python3 soclinks.py <repo>"""
import re, sys, glob, os
from urllib.parse import unquote
R = sys.argv[1] if len(sys.argv) > 1 else '.'
OK = {'https://www.instagram.com/notatpodcast', 'https://x.com/Notatpodcast', 'https://www.youtube.com/@NotatPodcast', 'https://www.tiktok.com/@notat_podcast',
      'https://www.snapchat.com/add/notatpodcast', 'https://www.linkedin.com/company/نوتات-notat'}
bad = []; n = 0
for f in sorted(glob.glob(R + '/**/*.html', recursive=True)):
    h = open(f, encoding='utf-8').read(); k = os.path.relpath(f, R)
    for u in set(re.findall(r'https://(?:[a-z]+\.)?linkedin\.com/company/[^"\'<>\s\\?#]+', h)):
        if unquote(u).rstrip('/') not in OK: bad.append(f'{k}: {u}')
    m = re.search(r'<ul class="fsoc">(.*?)</ul>', h, re.S)
    if not m: continue
    n += 1; got = {unquote(u).rstrip('/') for u in re.findall(r'href="([^"]+)"', m[1])}
    if got != OK: bad.append(f'{k}: footer differs: {sorted(got ^ OK)}')
if bad: print('ACCOUNT LINKS WRONG', len(bad)); print('\n'.join(bad[:40])); sys.exit(1)
print('account links ok on', n, 'pages')
