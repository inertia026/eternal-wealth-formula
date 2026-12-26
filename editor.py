"""EDITOR'S PICKS 1.0 - chooses 5 shares, only from the shares that Version 8, EFC-5 and Novel picked.
Plain Python 3.8 or newer, no add-ons.
  python editor.py decide 2027-01     joins the number points with the news check and writes the 5 picks
Number points (always the same answer for the same data):
  Agreement   +10 for every extra formula that picked the share
  Place       10, 7.5, 5, 2.5 or 0 for its best place on a formula's list
  Results day 0 to 10: rank inside the pool of the 3-day move around the last results, minus the KSE-100's move
  Trend       0 to 10: rank inside the pool of the price against its 200-day average
News points: five questions, -2 to +2 each, every answer with a source. A confirmed red flag removes the share.
The highest totals win, with at most 2 shares of one sector. Research only, not investment advice."""
import datetime as dt, json, os, re, sys
from bisect import bisect_left, bisect_right
from math import fsum, sqrt

FORMULAS = [('v8', 'Version 8'), ('efc', 'EFC-5'), ('novel', 'Novel')]
MONTHS = [('FIRST QU', 3), ('HALF', 6), ('NINE MON', 9), ('THIRD QU', 9), ('YEAR', 12)]

# ---------- reading results notices ----------
def read_results(notices):
    """notices: [{'datetime', 'text'}] of one company -> [(announced day, period end, months, basis, profit per share)]"""
    groups = {}
    for x in notices:
        if x['text']: groups.setdefault(x['datetime'][:19], []).append(' '.join(x['text'].upper().split()))
    out = set()
    for when, lines in groups.items():
        head = [t for t in lines if 'ENDED' in t and 'EPS' not in t]; eps = [t for t in lines if 'EPS' in t]
        if len(head) != 1 or len(eps) != 1: continue
        d = re.search(r'(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})', head[0]); n = re.search(r'(\(?)\s*(-?[\d,]*\.?\d+)', eps[0].split('EPS', 1)[1]); months = next((m for k, m in MONTHS if k in head[0]), None)
        if not d or not n or not months: continue
        try: end = dt.date(int(d[3]), int(d[2]), int(d[1])); value = float(n[2].replace(',', '')) * (-1 if n[1] else 1)
        except ValueError: continue
        day = dt.date.fromisoformat(when[:10])
        if not 0 <= (day - end).days <= 200: continue                       # a wrongly typed period
        other = ' '.join(t for t in lines if 'TAXATION' in t) + eps[0]
        out.add((day.isoformat(), end.isoformat(), months, 'U' if re.search(r'\bUNCO', other) else 'C' if re.search(r'\bCONS', other) else 'N', value))
    return sorted(out)

class Company:
    """profit per share and dividends of one company, in units of the market's price index"""
    def __init__(self, m, symbol, results, dividends, traded):
        self.m, self.s = m, symbol; self.res, self.div = [], []
        def scale(i):                                                       # index points per rupee on day i, so that splits do not matter
            while i >= 0 and i not in traded: i -= 1
            return m.P[symbol][i] / traded[i] if i >= 0 else None
        for day, end, months, basis, eps in results:
            i = bisect_left(m.days, day); k = scale(min(i, m.n - 1))
            if k: self.res.append((day, i, dt.date.fromisoformat(end), months, basis, eps * k, eps))
        for day, rs in dividends:
            i = bisect_left(m.days, day); k = scale(i - 1)
            if k: self.div.append((day, rs * k, rs))
    def profits(self, s):
        """(last four quarters, change of the year so far made yearly, the latest notice) known at the close of day s"""
        today = self.m.days[s]; old = (dt.date.fromisoformat(today) - dt.timedelta(270)).isoformat(); known = [r for r in self.res if r[0] <= today]
        for basis, others in (('C', 'CN'), ('U', 'UN'), ('N', 'NUC')):       # a notice without a label may stand in for a labelled one
            R = [r for r in known if r[4] == basis]
            if not R or R[-1][0] < old: continue
            now = max(R, key=lambda r: (r[2], r[0]))
            if any(r[2] > now[2] for r in known): continue                  # a newer notice exists in another form
            def find(end, months):
                for b in others:
                    x = [r for r in known if r[4] == b and r[3] == months and abs((r[2] - end).days) <= 5]
                    if x: return x[-1]
            ly = find(now[2] - dt.timedelta(365), now[3]); full = now if now[3] == 12 else find(now[2] - dt.timedelta(round(now[3] * 30.44)), 12)
            if not ly: continue
            year = now[5] if now[3] == 12 else now[5] + full[5] - ly[5] if full else None
            return year, (now[5] - ly[5]) * 12 / now[3], now, ly
        return None, None, None, None
    def stale(self, s):
        """True if the last results notice is older than 270 days"""
        today = self.m.days[s]; x = [r[0] for r in self.res if r[0] <= today]; return not x or x[-1] < (dt.date.fromisoformat(today) - dt.timedelta(270)).isoformat()
    def dividend_year(self, s):
        today = self.m.days[s]; old = (dt.date.fromisoformat(today) - dt.timedelta(365)).isoformat(); x = [d for d in self.div if old < d[0] <= today]
        return fsum(d[1] for d in x), fsum(d[2] for d in x), len(x)

def measures(m, company, s):
    """the raw numbers of one share at the close of day s; None = no data"""
    a = company.s; P, R = m.P[a], m.R[a]; price = P[s]; year, change, now, ly = company.profits(s)
    out = dict(cheap=year / price if year is not None else None, growing=change / price if change is not None else None, dividend=company.dividend_year(s)[0] / price)
    days = sorted({r[1] for r in company.res if 0 < r[1] and r[1] + 1 <= s <= r[1] + 71}); out['results'] = fsum(R[i] - m.kret[i] for i in range(days[-1] - 1, days[-1] + 2)) if days else None
    x = R[max(1, s - 119):s + 1]; mean = fsum(x) / len(x); out['calm'] = -sqrt(fsum((v - mean) ** 2 for v in x) / (len(x) - 1))
    w = [p for p in P[max(0, s - 199):s + 1] if p]; out['trend'] = price / (fsum(w) / len(w)) - 1
    out['stale'] = company.stale(s)
    return out

# ---------- points ----------
def rank10(values):
    v = {a: round(x, 12) for a, x in values.items() if x is not None}; o = sorted(v.values()); n = len(o)
    return {a: 10 * (bisect_left(o, v[a]) + bisect_right(o, v[a]) - 1) / 2 / (n - 1) if a in v and n > 1 else 5.0 for a in values}

def pool_of(lists):
    """lists: {formula: five shares in order} -> {share: {formula: place}}"""
    pool = {}
    for k, _ in FORMULAS:
        for i, a in enumerate(lists[k][:5]): pool.setdefault(a, {})[k] = i + 1
    return pool

def points(pool, raw):
    r, t = rank10({a: raw[a]['results'] for a in pool}), rank10({a: raw[a]['trend'] for a in pool}); out = {}
    for a, f in pool.items():
        p = dict(agree=10.0 * (len(f) - 1), place=12.5 - 2.5 * min(f.values()), results=r[a], trend=t[a]); p['numbers'] = sum(p.values()); out[a] = {k: round(v, 6) for k, v in p.items()}
    return out

def order(total, sector, most=2, removed=()):
    """the whole pool in buying order: highest totals first, at most `most` shares of one sector among the first five; ties alphabetical"""
    left = sorted((a for a in total if a not in removed), key=lambda a: (-round(total[a], 6), a)); top = []
    for a in left:
        if len(top) < 5 and sum(sector[b] == sector[a] for b in top) < most: top.append(a)
    return top + [a for a in left if a not in top]

# ---------- the news check ----------
QUESTIONS = [('news', 'Company news'), ('profits', 'Profits'), ('strength', 'Money and debt'), ('sector', 'Sector and government'), ('ahead', 'The month ahead')]
FLAGS = ['default or insolvency', 'trading suspended or moved to the defaulters list', 'auditor refused or gave an adverse opinion', 'fraud case by a regulator or court', 'being delisted or bought out at a fixed price', 'no accounts published for 270 days']

def check_research(sheet, res):
    """stops with a clear message if the news file breaks a rule"""
    bad = []; pool = {x['symbol'] for x in sheet['shares']}
    if res.get('signal') != sheet['signal']: bad.append('signal must be ' + sheet['signal'])
    if set(res.get('shares', {})) != pool: bad.append('shares must be exactly ' + ' '.join(sorted(pool)))
    for a, x in res.get('shares', {}).items():
        if set(x.get('answers', {})) != {k for k, _ in QUESTIONS}: bad.append(a + ': needs the five answers ' + ', '.join(k for k, _ in QUESTIONS)); continue
        for k, v in x['answers'].items():
            if v.get('score') not in (-2, -1, 0, 1, 2) or isinstance(v.get('score'), bool): bad.append(f'{a} {k}: score must be -2 to 2')
            if v.get('score') and not re.match(r'https?://[^\s"<>]+$', v.get('source', '')) and v.get('source') != 'accounts': bad.append(f'{a} {k}: a score other than 0 needs a source link, or "accounts"')
            if not 10 <= len(v.get('fact', '')) <= 320: bad.append(f'{a} {k}: fact must have 10 to 320 letters')
        for k in ('why', 'risk'):
            if not 20 <= len(x.get(k, '')) <= 700: bad.append(f'{a}: {k} must have 20 to 700 letters')
        if x.get('red_flag') and (x['red_flag'].get('kind') not in FLAGS or not x['red_flag'].get('source', '').startswith('http')): bad.append(a + ': red_flag needs a kind from the list and a source link')
    if bad: raise SystemExit('NEWS FILE NOT ACCEPTED\n' + '\n'.join(bad))

def deadline(month):
    """15:00 Pakistan time on the first weekday of the month, given in UTC"""
    d = dt.date.fromisoformat(month + '-01')
    while d.weekday() > 4: d += dt.timedelta(1)
    return dt.datetime(d.year, d.month, d.day, 10, 0)

def decide(sheet, res=None):
    sector = {x['symbol']: x['sector'] for x in sheet['shares']}; total, news, removed = {}, {}, {}
    if res and res.get('signal') == sheet['signal']:
        check_research(sheet, res)
        for a, x in res['shares'].items():
            news[a] = sum(v['score'] for v in x['answers'].values())
            if x.get('red_flag'): removed[a] = x['red_flag']['kind']
    for x in sheet['shares']: total[x['symbol']] = round(x['points']['numbers'] + news.get(x['symbol'], 0), 6)
    o = order(total, sector, removed=removed)
    return dict(month=sheet['month'], signal=sheet['signal'], status=sheet['status'], news_checked=(res or {}).get('checked') if news else None, picks=o[:5], reserve=o[5:], removed=removed, news=news, total=total)

def save(path, x):
    with open(path + '.tmp', 'w', encoding='utf-8', newline='\n') as f: json.dump(x, f, indent=1, sort_keys=True, ensure_ascii=False); f.write('\n')
    os.replace(path + '.tmp', path)

def main(month):
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'docs', 'data', 'editor'); path = lambda kind: os.path.join(folder, f'{month}.{kind}.json'); J = lambda p: json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None
    sheet, res, old = J(path('sheet')), J(path('news')), J(path('picks'))
    if not sheet: raise SystemExit('no number sheet for ' + month)
    if sheet['status'] == 'FINAL' and old and old['status'] == 'FINAL' and dt.datetime.now(dt.timezone.utc).replace(tzinfo=None) >= deadline(month): raise SystemExit(f'LOCKED: the list of {month} cannot be changed after 15:00 on its first weekday')
    x = decide(sheet, res); save(path('picks'), x)
    print(month, x['status'], '| signal', x['signal'], '| news checked', x['news_checked'], '| PICKS', ' '.join(x['picks']), '| next', ' '.join(x['reserve'][:3]), '| removed', x['removed'] or 'none')

if __name__ == '__main__':
    if len(sys.argv) != 3 or sys.argv[1] != 'decide' or not re.match(r'\d{4}-\d\d$', sys.argv[2]): sys.exit(__doc__)
    main(sys.argv[2])
