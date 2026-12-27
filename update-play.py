"""Put the built game from a clone of titanhike-play in play/ (https://surgelands.com/play/).

Usage: python3 update-play.py ../titanhike-play
Then commit and push. Only play/ is touched, and titanhike-play itself is never changed:
friends' saves are tied to that address, so it must stay online without a redirect.
"""
import pathlib, shutil, sys

src = pathlib.Path(sys.argv[1]).resolve()
dst = pathlib.Path(__file__).resolve().parent / 'play'
html = (src / 'index.html').read_text(encoding='utf-8')

# (old text, new text): the game's own links, and a contact address for players who don't know Bastia
CHANGES = [
    ('https://bastiabulck.github.io/titanhike-play/', 'https://surgelands.com/play/'),
    ('Questions about privacy? Just ask Bastia.', 'Questions about privacy? Mail hello@surgelands.com.'),
    ('Vragen over privacy? Vraag het gewoon aan Bastia.', 'Vragen over privacy? Mail hello@surgelands.com.'),
]
for old, new in CHANGES:
    if old not in html and new not in html:
        sys.exit(f'Not found in the game, check update-play.py: {old}')
    html = html.replace(old, new)

if dst.exists():
    shutil.rmtree(dst)
shutil.copytree(src, dst, ignore=shutil.ignore_patterns('.git', 'README.md', '.nojekyll'))
(dst / 'index.html').write_text(html, encoding='utf-8')
print(f'play/ updated: {sum(1 for f in dst.rglob("*") if f.is_file())} files')
