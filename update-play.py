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
    # visits are counted on this address, so the privacy texts have to say so
    ('No account, no ads, no tracking. Bastia does not see it.', 'No account, no ads. Bastia can not see your game. We only count visits and how far new players get, without cookies.'),
    ('No account, no ads, no tracking. Bastia can not see it.', 'No account, no ads. Bastia can not see your game. We only count visits and how far new players get, without cookies.'),
    ('Geen account, geen reclame, geen volgsoftware. Bastia ziet het niet.', 'Geen account, geen reclame. Bastia kan je spel niet zien. We tellen enkel bezoeken en hoe ver nieuwe spelers raken, zonder cookies.'),
    ('Geen account, geen reclame, geen volgsoftware. Bastia kan het niet zien.', 'Geen account, geen reclame. Bastia kan je spel niet zien. We tellen enkel bezoeken en hoe ver nieuwe spelers raken, zonder cookies.'),
    ('There is no account, no advertising and no tracking software.', 'There is no account and no advertising.'),
    ('Er is geen account, geen reclame en geen volgsoftware.', 'Er is geen account en geen reclame.'),
    ("'pv.web':'The game runs on GitHub Pages.", "'pv.web':'We count visits with Cloudflare Web Analytics: the page, country, device type and the site you came from. It uses no cookies. To see where new players stop, we count four moments of a new game the same way: started, won the first fight, won room 5 and won room 10. We only see totals, not who it was. It never gets your sport, steps, sleep or saved game. Cloudflare does briefly process your IP address. The game runs on GitHub Pages."),
    ("'pv.web':'Het spel draait op GitHub Pages.", "'pv.web':'We tellen bezoeken met Cloudflare Web Analytics: de pagina, het land, het soort toestel en de site waar je vandaan komt. Dat gebruikt geen cookies. Om te zien waar nieuwe spelers stoppen, tellen we op dezelfde manier vier momenten van een nieuw spel: gestart, eerste gevecht gewonnen, kamer 5 gewonnen en kamer 10 gewonnen. We zien enkel totalen, niet wie het was. Het krijgt nooit je sport, stappen, slaap of bewaarde spel. Cloudflare verwerkt wel kort je IP-adres. Het spel draait op GitHub Pages."),
    ('Last updated: 25 December 2026', 'Last updated: 29 December 2026'),
    ('Laatst bijgewerkt: 25 december 2026', 'Laatst bijgewerkt: 29 december 2026'),
]
for old, new in CHANGES:
    if old not in html and new not in html:
        sys.exit(f'Not found in the game, check update-play.py: {old}')
    html = html.replace(old, new)

TOKEN = '26dd139aba1c4d6191e43477c6bd350f'
# Visit counter. Not loaded when the address holds steps (iPhone shortcut) or a race link: that is personal.
COUNTER = """<script>
if(!/[?&#](steps|stappen|race)=/.test(location.href+' '+((performance.getEntriesByType('navigation')[0]||{}).name||''))){
  const s=document.createElement('script'); s.type='module'; s.src='https://static.cloudflareinsights.com/beacon.min.js';
  s.dataset.cfBeacon='{"token": "TOKEN"}'; document.body.append(s);
}
</script>
""".replace('TOKEN', TOKEN)
head, end, tail = html.rpartition('</body>')
html = head + COUNTER + end + tail if end else html + COUNTER

if dst.exists():
    shutil.rmtree(dst)
shutil.copytree(src, dst, ignore=shutil.ignore_patterns('.git', 'README.md', '.nojekyll'))
(dst / 'index.html').write_text(html, encoding='utf-8')

# Where do new players stop? The game (count.js) opens one of these empty pages, hidden, at four moments of a new game.
# Each shows up as a page view of /play/count/... in Cloudflare Web Analytics.
(dst / 'count').mkdir()
for name in ('start', 'first-fight', 'room-5', 'room-10'):
    if f"'{name}'" not in html and f'"{name}"' not in html:
        print(f'Note: this build of the game does not count "{name}" yet')
    (dst / 'count' / f'{name}.html').write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>{name}</title></head><body>
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{TOKEN}"}}'></script>
</body></html>
''', encoding='utf-8')
print(f'play/ updated: {sum(1 for f in dst.rglob("*") if f.is_file())} files')
