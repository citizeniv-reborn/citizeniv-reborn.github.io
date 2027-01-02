# Builds the site from src/pages/*.md.  Needs Python 3 and: pip install markdown pygments
# English pages go to the root, the others to uk/ and ru/. Translations are in src/lang: "English text<TAB>translation", one per line.
import re, os, sys, json, html, markdown
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n
from pygments import highlight
from pygments.lexers import get_lexer_by_name
from pygments.formatters import HtmlFormatter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(HERE)
LANGS = [('en', 'EN', 'English'), ('uk', 'УКР', 'Українська'), ('ru', 'РУС', 'Русский')]  # the order in the header
DICT = {g: dict(l.split('\t') for l in open(os.path.join(HERE, 'lang', g + '.txt'), encoding='utf-8').read().splitlines() if l) for g, _, _ in LANGS[1:]}
LANG, MISSING, IDS = 'en', set(), {}
def T(s):
    if LANG == 'en': return s
    if any(s == x[0] for x in OWN): return s
    if s not in DICT[LANG]: MISSING.add((LANG, s))
    return DICT[LANG].get(s, s)
def name(s): return i18n.one(s, lambda x: DICT[LANG].get(x, x)) if LANG != 'en' and isinstance(s, str) else s  # names of keys: Esc and Tab stay as they are
LINES = [('Learn Lua', ['lua', 'lua-basics', 'lua-logic', 'lua-functions', 'lua-switch', 'lua-errors', 'lua-practice']),
 ('Start', ['what', 'install', 'join', 'trouble']),
 ('Server', ['server-start', 'moreplayers', 'config', 'rcon', 'updates', 'red-rp']),
 ('Scripting', ['first-resource', 'manifest', 'threads', 'events', 'exports', 'nui', 'server-lua']),
 ('Game world', ['players', 'cars', 'ai', 'network', 'spawn', 'draw']),
 ('Models and maps', ['stream-models', 'add-vehicles', 'game-files', 'add-map', 'replace-map']),
 ('Reference', ['natives', 'own-natives', 'natives-how', 'server-api', 'events-ref', 'weapons', 'vehicles-list', 'weather', 'keys', 'colors', 'links']),
 ('Recipes', ['commands', 'blips', 'teleport', 'saves', 'speed'])]
def joaat(s):
    h = 0
    for c in s.lower().encode(): h = (h + c) & 0xffffffff; h = (h + (h << 10)) & 0xffffffff; h ^= h >> 6
    h = (h + (h << 3)) & 0xffffffff; h ^= h >> 11; return (h + (h << 15)) & 0xffffffff
WEAPONS = [(1, 'Baseball bat'), (2, 'Pool cue'), (3, 'Knife'), (4, 'Grenade'), (5, 'Molotov cocktail'), (7, 'Pistol'), (9, 'Combat Pistol (Desert Eagle)'), (10, 'Pump shotgun'), (11, 'Combat shotgun (Baretta)'), (12, 'Micro SMG (Uzi)'), (13, 'SMG (MP5)'), (14, 'AK-47 assault rifle'), (15, 'M4 carbine'), (16, 'Combat sniper rifle'), (17, 'M40A1 sniper rifle'), (18, 'RPG')]
COLORS = [('^0', 'White', '#ffffff'), ('^1', 'Red', '#ff4444'), ('^2', 'Green', '#99cc00'), ('^3', 'Yellow', '#ffbb33'), ('^4', 'Blue', '#0099cc'), ('^5', 'Light blue', '#33b5e5'), ('^6', 'Purple', '#aa66cc'), ('^7', 'White', '#ffffff'), ('^8', 'Dark red', '#cc0000'), ('^9', 'Dark red', '#cc0000')]
FILETYPES = [('Vehicles', 'HANDLING CARCOLS CARGRP VEHOFF VEHICLEEXTRAS'),
 ('Peds and the player', 'PEDGRP PEDPERSONALITY PEDVARS PLAYER ANIMGRP MELEEANIMS ACTIONTABLE'),
 ('World', 'IDE IPL DELAYED_IDE DELAYED_IPL TIMECYCLE POPCYCLE VISUALSETTINGS'),
 ('Weapons and effects', 'WEAPONFX EXPLOSIONFX RMPTFX'),
 ('Interface', 'HUDCOLOR HUDDAT HUDTXD RADARBLIPS FMENUFILE FTXDFILE FDATFILE SAVEICON SCROLLBAR TICKBOXFILE HTML CREDITS'),
 ('Text and fonts', 'GXT FONTDAT FONTDATR FONTSTRTXD FONTTXD FONTTXDR'),
 ('Radio', 'RADIO RADIOLOGOS'),
 ('Other', 'DISABLE_FILE LBDATAFILE LBICONSFILE PLSETTINGSFEMALE PLSETTINGSLIGHT PLSETTINGSMALE')]
VEH = {'Cars': 'admiral banshee blista bobcat buccaneer cavalcade chavos cognoscenti comet coquette df8 dilettante dukes emperor emperor2 esperanto faction feltzer feroci feroci2 fortune futo fxt habanero hakumai huntley infernus ingot intruder landstalker lokus manana marbella merit minivan moonbeam oracle patriot perennial perennial2 peyote pinnacle pmp600 premier pres primo rancher rebla ruiner sabre sabre2 sabregt schafter sentinel solair stalion stratum stretch sultan sultanrs supergt turismo uranus vigero vigero2 vincent virgo voodoo washington willard',
 'Service vehicles and trucks': 'airtug ambulance benson biff boxville burrito burrito2 bus cabby e109 fbi firetruk flatbed forklift mrtasty mule noose nstockade packer phantom police police2 polpatriot pony pstockade ripley romero rom speedo steed stockade taxi taxi2 trash yankee',
 'Motorcycles': 'bobber faggio hellfury nrg900 pcj sanchez zombieb', 'Helicopters': 'annihilator maverick polmav tourmav', 'Boats': 'dinghy jetmax marquis predator reefer squalo tropic tuga'}
KEYS = [('Esc', 1), ('1–9', '2–10'), ('0', 11), ('Tab', 15), ('Q W E R T', '16–20'), ('Y U I O P', '21–25'), ('Enter', 28), ('Left Ctrl', 29), ('A S D F G', '30–34'), ('H J K L', '35–38'), ('Left Shift', 42), ('Z X C V B', '44–48'), ('N M', '49–50'), ('Space', 57), ('F1–F10', '59–68'), ('F11, F12', '87, 88'), ('Up arrow', 200), ('Left arrow', 203), ('Right arrow', 205), ('Down arrow', 208)]
def table(head, rows): return '| ' + ' | '.join(head) + ' |\n|' + '---|' * len(head) + '\n' + '\n'.join('| ' + ' | '.join(str(x) for x in r) + ' |' for r in rows)
def vehicles():
    o = ''
    for k, v in VEH.items():
        o += '\n## ' + T(k) + '\n\n<div class="models">' + ''.join('<button type="button" data-name="%s" title="%s"><b>%s</b><span>0x%08X</span></button>' % (n, T('Copy the name'), n, joaat(n)) for n in v.split()) + '</div>\n'
    return o
def natives(): return '''<div id="natives"><div class="tools"><input id="nq" type="search" placeholder="%s" aria-label="%s"><select id="nc" aria-label="%s"><option value="">%s</option><option value="known">%s</option><option value="m1">%s</option><option value="m4">%s</option><option value="m8">%s</option></select></div><p class="count" id="ncount" aria-live="polite"></p><div id="nl"></div><button class="wide" id="nm" type="button">%s</button></div>''' % tuple(T(x) for x in ('Name, parameter, hash or description', 'Search natives', 'Section', 'All sections', 'With a description', 'Does nothing', 'Hidden parameters', 'Doubtful', 'Show more'))
def slug(t, used):
    s = re.sub(r'[^\w]+', '-', re.sub('<.*?>', '', t).lower()).strip('-') or 'p'; b = s; i = 2
    while s in used: s = b + '-' + str(i); i += 1
    used.add(s); return s
# natives that only this client has: own-natives.txt. They get into natives.js as a section of their own
OWN = [[x.strip() for x in (l + ' ').split(' |')] for l in open(os.path.join(HERE, 'own-natives.txt'), encoding='utf-8').read().splitlines() if l.strip() and l[0] != '#']
OWN_CAT = 'Added in our client'
def own_table(): return table([T('Native'), T('What it does')], [('[`%s`](#%s)' % (n, n.lower()), T(d)) for n, p, r, t, d in OWN])
def own_list():
    f = os.path.join(OUT, 'assets', 'natives.js'); cats, nat = open(f, encoding='utf-8').read().split(';\nwindow.NATIVES=')
    cats = [c for c in json.loads(cats.split('=', 1)[1]) if c != OWN_CAT] + [OWN_CAT]; k = len(cats) - 1
    nat = [n for n in json.loads(nat.rstrip(';\n')) if n[3] != k]
    page = open(os.path.join(HERE, 'pages', 'own-natives.md'), encoding='utf-8').read()
    for n, p, r, t, d in OWN:
        assert '\n## ' + n + '\n' in page, n + ': no section in pages/own-natives.md'
        nat.append([n, 0, p.replace(' ', ''), k, [x.strip() for x in r.split(',') if x.strip()], d, 0, t, 0])
    nat.sort(key=lambda n: n[0].lower())
    j = lambda x, sep: json.dumps(x, ensure_ascii=False, separators=sep)
    open(f, 'w', encoding='utf-8', newline='\n').write('window.NATIVE_CATS=' + j(cats, (', ', ': ')) + ';\nwindow.NATIVES=' + j(nat, (',', ':')) + ';')
own_list()
BLOCKS = []
def code(m):
    pad, lang, body = m.group(1), m.group(2), m.group(3)
    if pad: body = re.sub('^' + pad, '', body, flags=re.M)
    h = highlight(body, get_lexer_by_name(lang or 'text'), HtmlFormatter(nowrap=True))
    BLOCKS.append('<div class="code"><pre><code>' + h.rstrip('\n') + '</code></pre></div>')
    return pad + 'CODEBLOCK%dX' % (len(BLOCKS) - 1)
def colors(): return '<table><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>' % (T('Code'), T('Colour')) + ''.join('<tr><td><code>%s</code></td><td><span class="swatch" style="background:%s"></span>%s</td></tr>' % (c, v, T(n)) for c, n, v in COLORS) + '</tbody></table>'
def render(page):
    raw = open(os.path.join(HERE, 'pages', page + '.md'), encoding='utf-8').read(); raw = i18n.pieces(raw, T)
    title, body = raw.split('\n', 1)
    body = body.replace('@@WEAPONS@@', table([T('Number'), T('Weapon')], [(i, T(w)) for i, w in WEAPONS])).replace('@@OWN@@', own_table()).replace('@@KEYS@@', table([T('Key'), T('Code')], [(name(a), b) for a, b in KEYS])).replace('@@VEHICLES@@', vehicles()).replace('@@NATIVES@@', natives()).replace('@@COLORS@@', colors()).replace('@@FILETYPES@@', table([T('Group'), T('Types')], [(T(k), ' '.join('`%s`' % x for x in v.split())) for k, v in FILETYPES]))
    body = re.sub(r'\+\+(.+?)\+\+', r'<kbd>\1</kbd>', re.sub(r'^([ ]*)```(\w*)\n(.*?)^\1```', code, body, flags=re.S | re.M))
    h = markdown.markdown(body, extensions=['tables', 'admonition', 'md_in_html', 'sane_lists'], tab_length=4)
    h = re.sub(r'(?:<p>)?CODEBLOCK(\d+)X(?:</p>)?', lambda m: BLOCKS[int(m.group(1))], h)
    h = h.replace('<table>', '<div class="scroll"><table>').replace('</table>', '</table></div>'); toc, used = [], []; seen = set()
    def head(m):
        s = slug(m.group(2), seen) if LANG == 'en' else IDS[page][len(used)]; used.append(s)  # the same anchors in every language
        if m.group(1) == '2': toc.append((s, re.sub('<.*?>', '', m.group(2))))
        return '<h%s id="%s"><a href="#%s">%s</a></h%s>' % (m.group(1), s, s, m.group(2), m.group(1))
    h = re.sub(r'<h([23])>(.*?)</h\1>', head, h, flags=re.S)
    if LANG == 'en': IDS[page] = used
    h = h.replace('href="files/', 'href="%sfiles/' % base())
    return title.strip(), h, toc
def base(): return '' if LANG == 'en' else '../'
def switch(file): return '<nav class="lang" aria-label="%s">%s</nav>' % (T('Language'), ''.join('<a href="%s%s" lang="%s" hreflang="%s" data-lang="%s" title="%s"%s>%s</a>' % (base() if g == 'en' else base() + g + '/', file, g, g, g, full, ' aria-current="true"' if g == LANG else '', short) for g, short, full in LANGS))
# Only the English pages choose a language: the one picked in the header, or else the one of the system. A page opened in uk/ or ru/ stays as it is.
CHOOSE = r'''<script>(function(){var w;try{w=(location.search.match(/[?&]lang=(\w+)/)||[])[1]||localStorage.getItem('lang')}catch(e){}if(!w)w=((navigator.languages||[])[0]||navigator.language||'').slice(0,2).toLowerCase();if(w==='uk'||w==='ru')location.replace(w+'/%s'+location.hash)})()</script>'''
# The address of the site. Search engines need full addresses: for them there are canonical and hreflang in every page, sitemap.xml and robots.txt
SITE_URL = 'https://citizeniv-reborn.github.io/'
def at(lang, file): return SITE_URL + ('' if lang == 'en' else lang + '/') + ('' if file == 'index.html' else file)
ABOUT = ''      # what the page is about: the beginning of its text, search engines show it under the link
def about(body):
    t = html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', '', ' '.join(re.findall(r'<p>(.*?)</p>', body, re.S)[:2])))).strip()
    return t if len(t) < 165 else t[:160].rsplit(' ', 1)[0].rstrip(',.:;') + '…'
def found(file, title):
    t = ''.join('<link rel="alternate" hreflang="%s" href="%s">' % (g, at(g, file)) for g, _, _ in LANGS)
    d = html.escape(ABOUT or T('CitizenIV: multiplayer for GTA IV with up to 150 players, downloads and a developer wiki'))
    return '<link rel="canonical" href="%s">%s<link rel="alternate" hreflang="x-default" href="%s">\n<meta property="og:type" content="website"><meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%sassets/logo.png">\n' % (at(LANG, file), t, at('en', file), html.escape(title), d, at(LANG, file), SITE_URL)
def shell(file, title, body, cls='', extra=''):
    b = base(); words = '' if LANG == 'en' else '<script>window.L=%s</script>' % json.dumps({x: T(x) for x in JSWORDS}, ensure_ascii=False, separators=(',', ':'))
    return '''<!DOCTYPE html>
<html lang="%s" data-base="%s"><head><meta charset="utf-8">%s<meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title>
<meta name="description" content="%s"><link rel="icon" href="%sassets/icon.ico" sizes="any"><link rel="stylesheet" href="%sassets/style.css">
%s</head><body class="%s">
<header class="bar"><div><a class="brand" href="index.html"><img src="%sassets/logo.png" alt="CitizenIV" width="127" height="30"></a><a class="hide" href="what.html">%s</a><a class="hide" href="moreplayers.html">%s</a><a class="hide" href="natives.html">%s</a><a class="down" href="downloads.html">%s</a><a class="hide" data-link="discord">Discord</a><button class="find" type="button">%s <kbd>Ctrl K</kbd></button>%s</div></header>
%s
<footer><div class="wrap"><p>%s</p><p>%s</p></div></footer>
<dialog class="dlg" id="search" aria-label="%s"><form><input type="search" placeholder="%s" autocomplete="off" aria-label="%s"></form><div class="hits"></div></dialog>
<script src="%sassets/site-config.js"></script>%s%s<script src="%sassets/app.js"></script></body></html>''' % (LANG, b, CHOOSE % file if LANG == 'en' else '', html.escape(title), html.escape(ABOUT or T('CitizenIV: multiplayer for GTA IV with up to 150 players, downloads and a developer wiki')), b, b, found(file, title), cls, b, T('Wiki'), T('150 players'), T('Natives'), T('Downloads'), T('Search'), switch(file), body, T('CitizenIV: Reborn is a community project, kept alive by its players.'), T('Not affiliated with Rockstar Games or Take-Two Interactive. Grand Theft Auto is their trademark. You need your own copy of GTA IV to play.'), T('Search'), T('What are you looking for?'), T('What are you looking for?'), b, extra, words, b)
JSWORDS = re.findall(r"\bT\('([^']+)'\)", open(os.path.join(OUT, 'assets', 'app.js'), encoding='utf-8').read())
def save(n, t): d = os.path.join(OUT, '' if LANG == 'en' else LANG); os.makedirs(d, exist_ok=True); open(os.path.join(d, n), 'w', encoding='utf-8', newline='\n').write(t)
def tx(t): return re.sub(r'@\{(.*?)\}', lambda m: base() if m.group(1) == 'base' else T(m.group(1)), t)
def build():
    global P, ABOUT
    suffix = '' if LANG == 'en' else '-' + LANG
    scripts = '<script src="%sassets/natives.js"></script>' % base() + ('<script src="%sassets/natives%s.js"></script>' % (base(), suffix) if suffix else '')
    P = {n: render(n) for _, ps in LINES for n in ps}; order = [(i + 1, n) for i, (_, ps) in enumerate(LINES) for n in ps]
    index = []
    for k, (line, n) in enumerate(order):
        title, body, toc = P[n]
        rail = ''.join('<details class="l%d"%s><summary><span class="bullet">%d</span>%s</summary><ul class="stops">%s</ul></details>' % (i + 1, ' open' if i + 1 == line else '', i + 1, T(name), ''.join('<li><a href="%s.html"%s>%s</a></li>' % (p, ' aria-current="page"' if p == n else '', html.escape(P[p][0])) for p in ps)) for i, (name, ps) in enumerate(LINES))
        nav = ''.join('<a class="l%d" href="%s.html"><small>%s</small>%s</a>' % (order[j][0], order[j][1], lab, html.escape(P[order[j][1]][0])) for j, lab in ((k - 1, T('Previous page')), (k + 1, T('Next page'))) if 0 <= j < len(order))
        t = '<nav class="toc" aria-label="%s"><b>%s</b>' % (T('On this page'), T('On this page')) + ''.join('<a href="#%s">%s</a>' % x for x in toc) + '</nav>' if len(toc) > 1 else '<div></div>'
        ABOUT = about(body)
        save(n + '.html', shell(n + '.html', title + ' | CitizenIV', '<div class="sign l%d"><div class="wrap head"><span class="bullet" title="%s">%d</span><h1>%s</h1></div></div><div class="wrap wiki l%d"><nav class="rail" aria-label="%s">%s</nav><main><article>%s<nav class="next" aria-label="%s">%s</nav></article></main>%s</div>' % (line, T(LINES[line - 1][0]), line, html.escape(title), line, T('Wiki pages'), rail, body, T('Neighbouring pages'), nav, t), extra=scripts if n == 'natives' else ''))
        plain = lambda x: html.unescape(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', x))).strip()
        bits = re.split(r'<h2 id="([^"]+)">(.*?)</h2>', body); index.append(dict(u=n + '.html', l=line, t=title, h='', x=plain(bits[0])[:600]))
        for j in range(1, len(bits), 3): index.append(dict(u=n + '.html#' + bits[j], l=line, t=title, h=plain(bits[j + 1]), x=plain(bits[j + 2])[:1500]))
    open(os.path.join(OUT, 'assets', 'search-index%s.js' % suffix), 'w', encoding='utf-8', newline='\n').write('window.INDEX=' + json.dumps(index, ensure_ascii=False, separators=(',', ':')) + ';')
    cols = ''.join('<section class="col l%d"><h2><span class="bullet">%d</span>%s</h2><ul class="stops">%s</ul></section>' % (i + 1, i + 1, T(name), ''.join('<li><a href="%s.html">%s</a></li>' % (p, html.escape(P[p][0])) for p in ps)) for i, (name, ps) in enumerate(LINES) if i)
    learn = '<section class="learn l1"><h2><span class="bullet">1</span>%s</h2><p>%s</p><ul>%s</ul></section>' % (T(LINES[0][0]), T('Never programmed? Coming from another language? Start here and write a game in the chat of your own server.'), ''.join('<li><a href="%s.html">%s</a></li>' % (p, html.escape(P[p][0])) for p in LINES[0][1]))
    ABOUT = ''
    save('index.html', shell('index.html', T('CitizenIV: GTA IV multiplayer'), tx('''<div class="sign"><div class="wrap hero"><h1><img src="@{base}assets/logo.png" alt="CitizenIV" width="747" height="177">@{GTA&nbsp;IV online, up&nbsp;to 150&nbsp;players on&nbsp;one server}</h1><div><p>@{Install the client and join your friends, or run a server and write a game mode for it in Lua.}</p><div class="go"><a class="l1" href="downloads.html#client">@{Download the client}<small>@{for players}</small></a><a class="l2" href="downloads.html#server">@{Download the server}<small>@{for owners}</small></a><a class="l3" href="first-resource.html">@{Write your first resource}<small>@{5 minutes}</small></a></div></div></div></div>
<section class="crowd"><div class="wrap"><div class="who"><h2>@{150 players in&nbsp;one city}</h2><p>@{GTA IV stops at 32. Our client and server let in more than four times as many, and your computer loads only those who are near.}</p><p class="more"><a href="moreplayers.html">@{How it works}</a> <a href="moreplayers.html#turn-it-on">@{Turn it on for your server}</a></p></div><div class="seats"><p class="a">@{32: the limit of the game}</p><p class="b">@{118 more with CitizenIV}</p><div aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div><dl><div><dt>@{Only near players are loaded}</dt><dd>@{Beyond 400 metres a player is just a point on the map. Friends at the other end of the city cost you nothing.}</dd></div><div><dt>@{Up to 127 players around you}</dt><dd>@{The nearest ones are chosen automatically and change as you move.}</dd></div><div><dt>@{Scripts stay almost the same}</dt><dd>@{Natives understand player numbers above 31. Only the end of the loop changes.}</dd></div></dl></div></section>
<div class="wrap">%s</div><main class="wrap map"><svg aria-hidden="true">%s</svg><div class="cols">%s</div></main>''') % (learn, ''.join('<path style="stroke:var(--l%d)"/>' % (i + 1) for i in range(1, len(LINES))), cols), 'home'))
    save('downloads.html', shell('downloads.html', T('Downloads') + ' | CitizenIV', tx('''<div class="sign"><div class="wrap head"><h1>@{Downloads}</h1></div></div><main class="wrap" style="padding-top:34px;padding-bottom:70px"><article>
<section class="dl l1" id="client"><h2>@{Client}</h2><p>@{For everyone who wants to play. Supports servers with up to 150 players. Works with GTA IV 1.0.7.0 and newer.}</p><p><a class="get" data-link="client">@{Download the client}</a></p><p>@{Opens our Discord, in the right channel.}</p><p><a href="install.html">@{How to install it}</a></p></section>
<section class="dl l2" id="server"><h2>@{Server}</h2><p>@{For those who want a server of their own, for up to 150 players. For Windows, with the default resources.}</p><p><a class="get" data-link="server">@{Download the server}</a></p><p>@{Opens our Discord, in the right channel.}</p><p><a href="server-start.html">@{How to set it up}</a></p></section>
<section class="dl l5" id="redrp"><h2>Red RP</h2><p>@{A complete roleplay server: jobs, factions, houses, businesses and a phone. Unpack and start.}</p><p><a class="get" data-link="redrp">@{Download Red RP}</a></p><p>@{Lies in the same Discord channel as the server.}</p><p><a href="red-rp.html">@{What is inside and how to set it up}</a></p></section>
<section class="dl l3" id="radmin"><h2>@{Radmin VPN and Discord}</h2><p>@{The community plays through a shared Radmin VPN network. Ask for its name on Discord.}</p><p><a data-link="radmin">@{Radmin VPN website}</a></p><p><a data-link="discord">@{Community Discord}</a></p></section></article></main>''')))
    print(LANG, len(order), 'pages,', len(index), 'search entries')
    if suffix:  # descriptions of natives in this language
        cats, nat = open(os.path.join(OUT, 'assets', 'natives.js'), encoding='utf-8').read().split(';\nwindow.NATIVES=')
        data = dict(cats=[T(c) for c in json.loads(cats.split('=', 1)[1])], d={n[0]: T(n[5]) for n in json.loads(nat.rstrip(';\n')) if len(n) > 5 and n[5]})
        open(os.path.join(OUT, 'assets', 'natives%s.js' % suffix), 'w', encoding='utf-8', newline='\n').write('window.NATIVE_TR=' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';')
for LANG, _, _ in LANGS: build()
for g, t in sorted(MISSING): print('no translation:', g, t)
files = ['index.html', 'downloads.html'] + [n + '.html' for _, ps in LINES for n in ps]
open(os.path.join(OUT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join('<url><loc>%s</loc></url>\n' % at(g, f) for g, _, _ in LANGS for f in files) + '</urlset>\n')
open(os.path.join(OUT, 'robots.txt'), 'w', encoding='utf-8', newline='\n').write('User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n' % SITE_URL)
open(os.path.join(OUT, '.nojekyll'), 'w').close()
# the page had another address before
for g, _, _ in LANGS:
    open(os.path.join(OUT, '' if g == 'en' else g, 'players64.html'), 'w', encoding='utf-8', newline='\n').write('<!doctype html><html lang="%s"><meta charset="utf-8"><title>CitizenIV</title><meta name="robots" content="noindex"><link rel="canonical" href="%s"><script>location.replace("moreplayers.html"+location.hash)</script><meta http-equiv="refresh" content="0;url=moreplayers.html"><a href="moreplayers.html">moreplayers.html</a></html>\n' % (g, at(g, 'moreplayers.html')))
