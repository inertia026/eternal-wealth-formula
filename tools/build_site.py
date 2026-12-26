"""Writes docs/index.html, docs/history.html and docs/technical.html from docs/data/live.json and the report. Plain Python, no add-ons."""
import datetime as dt, html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
D, PARTS, TESTED = J('docs', 'data', 'live.json'), J('tools', 'report_parts.json'), J('tools', 'tested_months.json')
K = [('v8', 'Version 8', 'Strong shares. In bad weather, the calmest of them.'), ('efc', 'EFC-5', 'Big companies that have dropped, once the selling goes quiet.'), ('novel', 'Novel', 'Quiet strength in shares that were forgotten for years.')]
MN = 'January February March April May June July August September October November December'.split(); E = html.escape
day = lambda s: (lambda d: f'{d.day} {MN[d.month - 1]}')(dt.date.fromisoformat(s)); dayy = lambda s: day(s) + ' ' + s[:4]; month = lambda ym: MN[int(ym[5:7]) - 1]; monthy = lambda ym: month(ym) + ' ' + ym[:4]
after = lambda ym, n=1: (lambda i: f'{i // 12}-{i % 12 + 1:02d}')(int(ym[:4]) * 12 + int(ym[5:7]) - 1 + n)
num = lambda v, d=1: f'{v:+.{d}f}%'.replace('-', '\u2212'); col = lambda v, d=1: f'<span class="{"up" if v > 0 else "down" if v < 0 else ""}">{num(v, d)}</span>'
REPO = 'https://github.com/inertia026/eternal-wealth-formula'

def page(name, title, desc, body):
    tabs = [('index.html', 'Picks'), ('history.html', 'History and understanding'), ('technical.html', 'Technical')]
    nav = ''.join(f'<a href="{f}"{" aria-current=page" if f == name else ""}>{t}</a>' for f, t in tabs)
    icon = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16' shape-rendering='crispEdges'%3E%3Cpath fill='%231d1633' d='M0 3h16v11H0z'/%3E%3Cpath fill='%23ffb400' d='M1 4h9v7H1z'/%3E%3Cpath fill='%23ff3d81' d='M4 6h3v3H4z'/%3E%3Cpath fill='%2300a7b5' d='M11 5h4v3h-4z'/%3E%3C/svg%3E"
    out = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{desc}"><link rel="icon" href="{icon}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jersey+10&amp;display=swap"><link rel="stylesheet" href="assets/style.css"></head>
<body><div class="top"><div class="wrap"><a class="brand" href="index.html">Eternal Wealth Formula</a><nav aria-label="Pages">{nav}</nav></div></div><div class="strip"></div>
{body}
<div class="strip"></div><footer class="foot"><div class="wrap"><p><b>Research only, not investment advice.</b> None of the three formulas is proven on future months. Past results say little about the next month, and you can lose money.</p><p>Results count price changes only, without cash dividends. The KSE-100 includes them. Share data: pyPSX. Index data: EODHD. The program and all notes are on <a href="{REPO}">GitHub</a>.</p></div></footer><script src="assets/pixels.js"></script></body></html>
'''
    open(os.path.join(ROOT, 'docs', name), 'w', encoding='utf-8', newline='\n').write(out)

def index():
    M = D['months']; now = next((e for e in reversed(M) if e['status'] in ('FINAL', 'PREVIEW'))); old = next((e for e in reversed(M) if e is not now and e.get('result')), None); pre = now['status'] == 'PREVIEW'; w = now['weather']; ym = now['month']; L = now['lists']
    who = {}
    for k, t, _ in K:
        for x in L[k]['picks']: who.setdefault(x['symbol'], []).append(t)
    gates = ''
    for k, t, motto in K:
        li = ''
        for i, x in enumerate(L[k]['picks']):
            o = [n for n in who[x['symbol']] if n != t]; also = f'<span class="also">also {E(" and ".join(o))}</span>' if o else ''
            li += f'<li><span class="no">{i + 1}</span><div><span class="sym">{E(x["symbol"])}</span>{also}</div><small>{E(x["name"])}</small><small class="why">{E(x["why"]).replace("-", chr(8722))}</small></li>'
        gates += f'<article class="gate {k}"><header><h3>{t}</h3><canvas data-truck="{k}" aria-hidden="true"></canvas><p>{motto}</p></header><ol>{li}</ol><footer>If one cannot be bought, next in line: <b>{", ".join(L[k]["reserve"][:3])}</b></footer></article>'
    if pre: lead = f'<div class="stamp">Preview</div><h1>15 shares for {monthy(ym)}</h1><p>Each formula picks 5. This preview uses prices up to the close on {dayy(now["signal"])}. <b>The final list replaces it on 1 {monthy(ym)}</b>, worked out from the last close of {month(after(ym, -1))}.</p>'
    else: lead = f'<div class="stamp final">Final list</div><h1>15 shares for {monthy(ym)}</h1><p>Each formula picks 5, worked out from the close on {dayy(now["signal"])}. The rule: buy them on the first trading day of {month(ym)}, and sell all of them on the first trading day of {month(after(ym))}.</p>'
    note = ''
    if now.get('notices_missing'): note += f'<p class="note"><b>Version 8 is not complete yet.</b> The newest results notices of {now["notices_missing"]} companies are still missing, so its list and its December result may change at the next update. EFC-5 and Novel do not use them.</p>'
    elif D.get('note'): note += '<p class="note"><b>Waiting for data.</b> The newest prices have not all arrived, so this page shows the last complete result. The next run tries again.</p>'
    r8 = f'The State Bank rate is {w["rate"]:g}%. Six months earlier it was {w["rate_before"]:g}%. ' + ('A higher rate means bad weather.' if w['rate_up'] else 'It is not higher, so this sign is fine.')
    al = f'The KSE-100 closed {abs(w["below_high"]):.1f}% below its highest close of the last month. ' + ('A fall of 5% that has not recovered means bad weather.' if w['alarm'] else 'The alarm starts at 5%, so this sign is fine.')
    weather = f'<section class="weather {"" if w["bad"] else "good"}"><div class="wrap"><h2>Market weather<b class="px">{"Bad" if w["bad"] else "Good"}</b></h2><p>{r8}</p><p>{al} {"So Version 8 buys the 5 calmest of its 15 strongest shares." if w["bad"] else "So Version 8 buys its 5 strongest shares."}</p></div></section>'
    last = ''
    if old:
        r = old['result']; names = [(k, t) for k, t, _ in K] + [('kse', 'KSE-100')]; v = dict(r['avg'], kse=r['kse']); lo, hi = min(0, *v.values()), max(0, *v.values()); a = lo - .04 * (hi - lo or 1); b = hi + .04 * (hi - lo or 1); at = lambda x: (x - a) / (b - a)
        lanes = ''.join(f'<div class="lane{" flip" if at(v[k]) > .5 else ""}" style="--at:{at(v[k]):.3f}"><canvas data-truck="{k}" aria-hidden="true"></canvas><span>{t} {num(v[k])}</span></div>' for k, t in names)
        rows = ''
        for i in range(5):
            rows += f'<tr><td>{i + 1}'
            for k, _, _ in K:
                x = r['rows'][k][i] if i < len(r['rows'][k]) else None; rows += f'<td><b class="s">{E(x["symbol"])}</b>{col(x["ret"])}' if x else '<td>'
            if i == 0: rows += f'<td class="whole" rowspan="5">{col(r["kse"])}<small>the whole index,<br>same dates</small>'
        rows += '<tr class="t sum"><td>Average' + ''.join(f'<td>{col(r["avg"][k])}' for k, _, _ in K) + f'<td>{col(r["kse"])}<tr class="sum"><td>After fees' + ''.join(f'<td>{col(r["net"][k])}' for k, _, _ in K) + f'<td>{col(r["kse"])}'
        rows += '<tr class="sum"><td>Against the KSE-100' + ''.join(f'<td>{col(r["net"][k] - r["kse"])}' for k, _, _ in K) + '<td>'
        m = old['month']; nx = month(after(m)); win = [t for k, t, _ in K if r['net'][k] > r['kse']]; word = {0: 'None of the three beat', 1: (win or [''])[0] + ' beat', 2: ' and '.join(win) + ' beat', 3: 'All three beat'}[len(win)]
        head = f'How {month(m)} went' if r['final'] else f'How {month(m)} is going'; look = f' These are the shares the rules would have picked from the close on {day(old["signal"])}.' if old['status'] == 'LOOKBACK' else f' These are the shares published for {month(m)}.'
        end = f'bought at the close on {day(r["buy"])} and sold at the close on {dayy(r["end"])}' if r['final'] else f'bought at the close on {day(r["buy"])}, valued at the close on {dayy(r["end"])}. The final result comes after the first close of {nx}'
        last = f'<section><div class="wrap"><h2>{head}</h2><p><b>{word} the KSE-100 {"" if r["final"] else "so far "}after fees.</b>{look} Every share was {end}.</p><div class="road">{lanes}<i class="zero" style="--at:{at(0):.3f}"></i></div><p class="zlab">Further right is better. The striped post is 0%, where everyone started. Averages before fees.</p><div class="scroll"><table class="big"><thead><tr><th>Share' + ''.join(f'<th class="f {k}">{t}' for k, t in names) + f'</thead><tbody>{rows}</table></div><p class="sub">Fees: 0.2% on every purchase and every sale.</p></div></section>'
    done = [(e['month'], e['result'], e['status']) for e in M if e.get('result') and e['result']['final']]; live = [m for m, _, _ in done]
    T = [(x['buy'][:7], x) for x in TESTED if x['buy'][:7] not in live][-11:]; line = lambda m, x, tag: f'<tr><td>{month(m)[:3]} {m[:4]}<td>{tag}' + ''.join(f'<td class="n">{"<b>" if x[k] > x["kse"] else ""}{col(x[k])}{"</b>" if x[k] > x["kse"] else ""}' for k in ('v8', 'efc', 'novel')) + f'<td class="n">{col(x["kse"])}'
    lines = ''.join(line(m, dict(r['net'], kse=r['kse']), 'Live' if st == 'FINAL' else 'Look-back') for m, r, st in reversed(done)) + ''.join(line(m, x, 'Test') for m, x in reversed(T))
    book = f'<section><div class="wrap"><h2>Month by month</h2><p>After fees, from first trading day to first trading day. Bold means better than the KSE-100. <b>Only rows marked Live were published before the month began.</b> The others were worked out later, so they prove less.</p><div class="scroll"><table class="big"><thead><tr><th>Month<th>Kind<th class="n f v8">Version 8<th class="n f efc">EFC-5<th class="n f novel">Novel<th class="n f kse">KSE-100</thead><tbody>{lines}</table></div></div></section>'
    n = ym if pre else after(ym); held = after(n, -1)
    sched = f'<section><div class="wrap"><h2>The timetable</h2><p>This page updates itself every month. No one has to press a button.</p><ol class="stops"><li><b>1 {month(n)}</b><p>Final list for {month(n)}, early in the morning Pakistan time. <span data-until="{n}-01T07:17:00+05:00"></span></p></li><li><b>First trading day</b><p>The rule sells the 5 old shares and buys the 5 new ones, in equal amounts.</p></li><li><b>Next morning</b><p>The final result of {month(held)} appears here, next to the KSE-100.</p></li><li><b>1 {month(after(n))}</b><p>The list for {month(after(n))}. Lists published as final are never changed.</p></li></ol><p class="sub" style="margin-top:26px">Last update: {dayy(D["updated"])}, with prices to {dayy(D["data_to"])}. State Bank ceiling rate used: {D["rate"]["value"]:g}%, last checked {dayy(D["rate"]["checked"]) if D["rate"].get("checked") else "at the start"}.</p></div></section>'
    page('index.html', f'Eternal Wealth Formula: shares for {monthy(ym)}', f'Three stock-picking formulas for the Pakistan Stock Exchange, with their picks for {monthy(ym)} and last month against the KSE-100.', f'<main><div class="hero"><canvas data-weather="{"bad" if w["bad"] else "good"}" role="img" aria-label="Three painted pixel trucks, one for each formula, driving {"through rain" if w["bad"] else "in the sun"}"></canvas></div><div class="wrap lead">{lead}</div><section style="padding-top:14px"><div class="wrap"><div class="gates">{gates}</div>{note}</div></section>{weather}{last}{book}{sched}</main>')

slug = lambda t: re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')[:40]
def history():
    toc = ''.join(f'<a class="{"p" if p["level"] == "h1" else ""}" href="#{slug(p["title"])}">{E(p["title"].split(", " + chr(34))[0])}</a>' for p in PARTS)
    body = ''.join(f'<{p["level"]} id="{slug(p["title"])}">{E(p["title"], quote=False)}</{p["level"]}>{p["html"]}' for p in PARTS)
    page('history.html', 'History and understanding: Eternal Wealth Formula', 'The full report: three formulas compared with the KSE-100, explained in easy English, with the exact rules.', f'<main class="wrap book"><nav class="toc" aria-label="Chapters">{toc}</nav><article class="report"><p><a class="get" href="Three-Formulas-Final-Report.pdf">Open as PDF</a></p>{body}</article></main>')
def technical():
    P = {p['title'].split('.')[0].split(':')[0]: p for p in PARTS}; S = ''
    for (k, t, motto), easy, rule in zip(K, ('Strategy 1', 'Strategy 2', 'Strategy 3'), 'EFG'):
        S += f'<section class="pair {k}" id="{k}" style="padding:0"><header><canvas data-truck="{k}" aria-hidden="true"></canvas><div><h2>{t}</h2>{motto}</div></header><div class="cols"><div><h3>In easy words</h3>{P[easy]["html"]}</div><div><h3>Exact rules</h3>{P[rule]["html"]}</div></div></section>'
    shared = ''.join(f'<h2 id="{slug(P[x]["title"])}">{E(P[x]["title"][3:], quote=False)}</h2>{P[x]["html"]}' for x in 'ABCDHJ')
    page('technical.html', 'Technical: Eternal Wealth Formula', 'The three strategies in easy words and as exact rules, side by side, with the program that gives the same answer every time.', f'<main class="wrap" style="padding-top:40px"><h1>How the three formulas work</h1><p style="font-size:17px;margin-top:16px">Each formula in easy words, with its exact rules beside them. The exact rules have no opinion in them: <b>the same data always gives the same shares</b>, whoever runs them.</p><p><a class="get" href="three_formulas.py" download>Download the program</a><a class="get" href="#run">How to run it</a></p>{S}<article class="report"><h1 id="run">For programmers and AI agents</h1>{P["Part 3"]["html"]}{shared}<h2>How this website updates itself</h2><p>A small job runs in the cloud on the first seven mornings of each month. It first proves that its copy of the program still gives the 432 known lists. Then it adds the new prices, works out the lists, and publishes them. If prices, the index or the results notices are late, it publishes nothing new and tries again. A list published as final is locked.</p><p>The raw prices are not published, because the data providers do not allow passing them on. The State Bank rate is kept in <a href="{REPO}/blob/main/rates.csv">rates.csv</a>.</p></article></main>')
if __name__ == '__main__':
    index(); history(); technical(); print('site built, data to', D['data_to'])
