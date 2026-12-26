"""THREE FORMULAS 1.0 - Version 8, EFC-5 and Novel 2.0 for the Pakistan Stock Exchange.
Plain Python 3.8 or newer. No add-ons, no internet, no random numbers.
  python three_formulas.py picks DATA_FOLDER 2026-11-30   five shares of each formula
  python three_formulas.py check DATA_FOLDER              proves this copy works correctly
Research only, not investment advice."""
import csv, hashlib, os, sys
from bisect import bisect_left, bisect_right
from math import fsum, sqrt

START = '2008-06-01'
V8_LIST = '''ABL ABOT AGL AGP AHCL AICL AIRLINK AKBL ANL APL ARPL ASL ATLH ATRL AVN BAFL BAHL BIPL
BML BNWM BOP BWCL CEPB CHCC CNERGY COLG CPHL CSAP DCR DGKC EFERT EFUG ENGRO ENGROH EPCL FABL
FATIMA FCCL FCEPL FFC FFL FHAM GADT GAL GATM GHGL GHNI GLAXO HALEON HASCOL HBL HCAR HGFA HINOON
HMB HUBC HUMNL IBFL ILP IMAGE INDU INIL ISL JDWS JVDC KAPCO KEL KOHC KOSM KTML LCI LOTCHEM LPL
LUCK MARI MCB MEBL MLCF MTL MUGHAL MUREB NATF NBP NCL NCPL NESTLE NML NPL NRL OGDC PABC PAEL
PAKT PGLC PIBTL PIOC PKGP PKGS POL POML POWER PPL PSEL PSO PSX PTC RMPL SAZEW SCBPL SEARL SHFA
SHJS SNGP SPWL SRVI SSGC SSOM SYS TCORP TGL THALL THCCL TPLRF1 TRG UBL UNITY UPFL WAFI YOUW'''
EFC_SECTORS = {
    'Energy Minerals': 'OGDC MARI PPL POL PSO',
    'Finance': 'MEBL UBL MCB HBL NBP SCBPL ABL BAFL BAHL AKBL FABL',
    'Process Industries': 'FFC ENGROH FATIMA EFERT',
    'Non-Energy Minerals': 'LUCK BWCL FCCL',
    'Consumer Non-Durables': 'PAKT NESTLE COLG UPFL ILP',
    'Utilities': 'HUBC KEL', 'Communications': 'PTC', 'Consumer Durables': 'ATLH INDU',
    'Technology Services': 'SYS', 'Producer Manufacturing': 'MTL'}
NOVEL_SECTORS = {
    'Commercial Banks': 'UBL NBP MCB BAFL BOP FABL HBL AKBL ABL BAHL',
    'Cement': 'DGKC LUCK MLCF FCCL PIOC CHCC KOHC',
    'Oil and Gas Marketing Companies': 'PSO WAFI SSGC SNGP',
    'Oil and Gas Exploration Companies': 'PPL MARI OGDC POL',
    'Textile Composite': 'NML NCL GATM ANL',
    'Power Generation and Distribution': 'HUBC KEL KAPCO PKGP',
    'Fertilizer': 'ENGRO FFC FATIMA',
    'Pharmaceuticals': 'GLAXO SEARL ABOT',
    'Refinery': 'ATRL NRL',
    'Technology and Communication': 'PTC TRG',
    'Food and Personal Care Products': 'FCEPL',
    'Cable and Electrical Goods': 'PAEL',
    'Insurance': 'AICL',
    'Automobile Assembler': 'HCAR',
    'Transport': 'PIBTL',
    'Paper, Board & Packaging': 'PKGS',
    'Glass and Ceramics': 'TGL',
}
# State Bank of Pakistan reverse repo (ceiling) rate: first day in force, percent.
# ADD EVERY NEW CHANGE HERE.
RATES = '''2007-08-01:10 2008-02-01:10.5 2008-05-23:12 2008-07-30:13 2008-11-13:15 2009-04-21:14 2009-08-17:13
2009-11-25:12.5 2010-08-02:13 2010-09-30:13.5 2010-11-30:14 2011-08-01:13.5 2011-10-10:12
2012-08-13:10.5 2012-10-08:10 2012-12-17:9.5 2013-02-11:9.5 2013-06-24:9 2013-09-16:9.5
2013-11-18:10 2014-11-17:9.5 2015-01-26:8.5 2015-03-24:8 2015-05-25:7 2015-09-14:6.5 2016-05-23:6.25
2018-01-29:6.5 2018-05-28:7 2018-07-16:8 2018-10-01:9 2018-12-03:10.5 2019-02-01:10.75
2019-04-01:11.25 2019-05-21:12.75 2019-07-17:13.75 2020-03-18:13.5 2020-03-25:12 2020-04-17:10
2020-05-18:9 2020-06-26:8 2021-09-21:8.25 2021-11-22:9.75 2021-12-15:10.75 2022-04-08:13.25
2022-05-24:14.75 2022-07-13:16 2022-11-28:17 2023-01-24:18 2023-03-03:21 2023-04-05:22 2023-06-27:23
2024-06-11:21.5 2024-07-30:20.5 2024-09-13:18.5 2024-11-05:16 2024-12-17:14 2025-01-28:13
2025-05-06:12 2025-12-16:11.5 2026-04-28:12.5 2026-10-27:13'''


def pct_rank(values):
    """values: {share: number}. Smallest gets 1/n, largest gets n/n, equal numbers share the average."""
    v = {s: round(x, 12) for s, x in values.items() if x is not None}
    order = sorted(v.values())
    n = len(order)
    return {s: (bisect_left(order, x) + 1 + bisect_right(order, x)) / 2 / n for s, x in v.items()}


def best(score):
    """highest score first; equal scores in alphabetical order"""
    return sorted(score, key=lambda s: (-round(score[s], 9), s))


def mean(x):
    return fsum(x) / len(x)


class Market:
    def __init__(self, folder):
        rows = lambda name: csv.DictReader(open(os.path.join(folder, name), encoding='utf-8-sig', newline=''))
        k = {r['date']: float(r['close']) for r in rows('kse100_daily.csv') if r['close'] and r['date'] >= START}
        self.days = sorted(k)
        self.at = {d: i for i, d in enumerate(self.days)}
        self.kse = [k[d] for d in self.days]
        self.kret = [0.0] + [b / a - 1 for a, b in zip(self.kse, self.kse[1:])]
        shares = set(V8_LIST.split()) | set(' '.join(EFC_SECTORS.values()).split())
        shares |= set(' '.join(NOVEL_SECTORS.values()).split())
        raw = {s: {} for s in shares}
        num = lambda t: float(t) if t else None
        for name in ('prices_history.csv', 'prices_daily.csv'):
            for r in rows(name):
                s, i = r['symbol'], self.at.get(r['date'])
                if s not in shares or i is None:
                    continue
                c = num(r['close'])
                if name == 'prices_daily.csv':
                    f = float(r['adj_factor'])
                    traded, vol = (c / f if c else None), float(r['volume'] or 0) * f
                else:
                    traded, vol = num(r['close_traded']), float(r['volume_traded'] or 0)
                if traded and traded > 0:
                    raw[s][i] = (c, traded, vol, num(r['open']), num(r['high']), num(r['low']))
        self.n = len(self.days)
        self.build(raw)
        self.notices = {}
        for r in rows('announcements.csv'):
            t = r['title'].lower()
            if 'financial result' in t and 'other th' not in t and r['date'] >= '2021' and r['symbol'] in shares:
                self.notices.setdefault(r['symbol'], set()).add(bisect_left(self.days, r['date']))
        self.rate = [tuple(x.split(':')) for x in RATES.split()]
        self.alarm = self.alarm_days()
        self.group = {}
        self.group_ret = {}

    def build(self, raw):
        """R = daily move, P = price index, VAL = rupees traded, OBS = number of priced days so far"""
        self.R, self.P, self.VAL, self.OBS, self.ON, self.BAR = {}, {}, {}, {}, {}, {}
        for s, d in raw.items():
            R, P, VAL, OBS, ON = [0.0] * self.n, [None] * self.n, [0.0] * self.n, [0] * self.n, [0] * self.n
            last, price, obs, bars = None, None, 0, {}
            for i in range(self.n):
                if i in d:
                    c, traded, vol, o, h, l = d[i]
                    if last is None:
                        price = 100.0
                    else:
                        c0, traded0, i0 = last
                        if c is not None and c0 is not None:
                            r = c / c0 - 1
                        else:
                            r = traded / traded0 - 1
                            day = self.days[i]
                            limit = 0.05 if day < '2020-03-01' else 0.075 if day < '2023-06-01' else 0.10
                            limit = max(limit, 1 / traded0) + 0.006
                            if abs(r) > limit * min(i - i0, 5):
                                r = 0.0
                        R[i] = r
                        price = price * (1 + r)
                    last, obs = (c, traded, i), obs + 1
                    VAL[i] = traded * vol
                    ON[i] = 1 if vol > 0 else 0
                    ok = c and o and h and l
                    bars[i] = tuple(price * x / c for x in (o, h, l)) if ok else (price, price, price)
                P[i], OBS[i] = price, obs
            self.R[s], self.P[s], self.VAL[s] = R, P, VAL
            self.OBS[s], self.ON[s], self.BAR[s] = OBS, ON, bars

    # ---------- VERSION 8 ----------
    def alarm_days(self):
        on, out = False, []
        for i in range(self.n):
            w = self.kse[max(0, i - 20):i + 1]
            if self.kse[i] <= max(w) * 0.95:
                on = True
            elif on and self.kse[i] > mean(w):
                on = False
            out.append(on)
        return out

    def top50(self, t):
        if t not in self.group:
            v = {}
            for s in V8_LIST.split():
                gone = s == 'ENGRO' and self.days[t] >= '2024-11-29'
                if not gone and self.OBS[s][t] >= 253 and sum(self.ON[s][t - 19:t + 1]) >= 15:
                    v[s] = fsum(self.VAL[s][t - 119:t + 1]) / 120
            self.group[t] = sorted(v, key=lambda s: (-round(v[s], 6), s))[:50]
        return self.group[t]

    def top50_return(self, t):
        if t not in self.group_ret:
            self.group_ret[t] = mean([self.R[s][t] for s in self.top50(t - 1)])
        return self.group_ret[t]

    def rate_on(self, i):
        return float([v for d, v in self.rate if d <= self.days[i]][-1])

    def bad_weather(self, s):
        return self.rate_on(s) > self.rate_on(s - 126) or self.alarm[s]

    def results_move(self, a, s):
        ok = [j for j in self.notices.get(a, ()) if 0 < j and j + 1 <= s <= j + 1 + 70]
        if not ok:
            return None
        j = max(ok)
        return fsum(self.R[a][i] - self.top50_return(i) for i in (j - 1, j, j + 1))

    def version8(self, s):
        G = self.top50(s)
        P, R = self.P, self.R
        M = pct_rank({a: P[a][s - 21] / P[a][s - 252] - 1 for a in G})
        H = pct_rank({a: P[a][s] / max(p for p in P[a][s - 251:s + 1] if p) - 1 for a in G})
        A = pct_rank({a: self.results_move(a, s) for a in G})
        strong = {a: M[a] + H[a] + A.get(a, 0.5) for a in G}
        order = best(strong)
        if not self.bad_weather(s):
            return order
        w = range(s - 119, s + 1)
        g = [self.top50_return(i) for i in w]
        down = [i for i in range(s - 251, s + 1) if self.kret[i] < 0]
        k = [self.kret[i] for i in down]
        def spread(x):
            m = mean(x)
            return sqrt(fsum((v - m) * (v - m) for v in x) / (len(x) - 1))
        def slope(y, x):
            my, mx = mean(y), mean(x)
            return fsum((a - my) * (b - mx) for a, b in zip(y, x)) / fsum((b - mx) * (b - mx) for b in x)
        c1 = pct_rank({a: -spread([R[a][i] for i in w]) for a in G})
        c2 = pct_rank({a: -slope([R[a][i] for i in w], g) for a in G})
        c3 = pct_rank({a: mean([R[a][i] for i in down]) for a in G})
        c4 = pct_rank({a: -slope([R[a][i] for i in down], k) for a in G})
        calm = {a: (c1[a] + c2[a] + c3[a] + c4[a]) / 4 for a in order[:15]}
        return sorted(calm, key=lambda a: (-round(calm[a], 9), order.index(a))) + order[15:]

    # ---------- EFC-5 ----------
    def efc5(self, s):
        months, i = [], s
        while len(months) < 6:
            m = self.days[i][:7]
            j = i
            while j > 0 and self.days[j - 1][:7] == m:
                j -= 1
            months.append((j, i))
            i = j - 1
        f = {}
        for sector, names in EFC_SECTORS.items():
            for a in names.split():
                P = self.P[a]
                if self.OBS[a][s] < 130 or sum(self.ON[a][s - 19:s + 1]) < 10:
                    continue
                c = [P[e] for _, e in months]
                if None in c:
                    continue
                vol = [fsum(self.VAL[a][i] / P[i] for i in range(b, e + 1) if P[i]) for b, e in months[:3]]
                bars = [self.BAR[a][i] for i in range(months[0][0], s + 1) if i in self.BAR[a]]
                if not bars:
                    bars = [(c[0], c[0], c[0])]
                op = bars[0][0]
                hi = max([x[1] for x in bars] + [c[0]])
                lo = min([x[2] for x in bars] + [c[0]])
                f[a] = [c[0] / c[2] - 1, c[0] / mean(c[:3]) - 1, c[0] / mean(c) - 1, c[0] / c[3] - 1,
                        vol[0] / mean(vol) if fsum(vol) > 0 else 0.0,
                        max(0.0, (hi - max(op, c[0])) / (hi - lo)) if hi > lo else 0.0]
        for names in EFC_SECTORS.values():
            here = [a for a in names.split() if a in f]
            if here:
                m = mean([f[a][3] for a in here])
                for a in here:
                    f[a][3] -= m
        score = {a: [] for a in f}
        for c, weight in enumerate((-1, -1, -1, -1, -1, 0.5)):
            x = [f[a][c] for a in sorted(f)]
            m = mean(x)
            sd = sqrt(fsum((v - m) * (v - m) for v in x) / (len(x) - 1))
            for a in f:
                score[a].append(weight * (f[a][c] - m) / sd if sd > 0 else 0.0)
        return best({a: fsum(v) for a, v in score.items()})

    # ---------- NOVEL 2.0 ----------
    def series(self, a):
        """Engro Corporation (ENGRO) continues as Engro Holdings (ENGROH) from 2 December 2024"""
        if a != 'ENGRO':
            return self.R[a], self.P[a], self.VAL[a], self.OBS[a]
        if not hasattr(self, 'engro'):
            c = bisect_right(self.days, '2024-11-29')
            R = self.R['ENGRO'][:c] + self.R['ENGROH'][c:]
            f = self.P['ENGRO'][c - 1] / 100.0
            P = self.P['ENGRO'][:c] + [p * f for p in self.P['ENGROH'][c:]]
            V = self.VAL['ENGRO'][:c] + self.VAL['ENGROH'][c:]
            O = self.OBS['ENGRO'][:c] + [self.OBS['ENGRO'][c - 1] + o for o in self.OBS['ENGROH'][c:]]
            self.engro = R, P, V, O
        return self.engro

    def novel(self, s):
        K = self.kret
        sector = {a: x for x, names in NOVEL_SECTORS.items() for a in names.split()}
        D = {a: self.series(a) for a in sector}
        U = [a for a in sorted(sector) if D[a][3][s] >= 1000]
        def part(measure, windows):
            ranks = [pct_rank({a: measure(a, n) for a in U}) for n in windows]
            return pct_rank({a: mean([r[a] for r in ranks]) for a in U})
        def silent(a, n):
            return mean([D[a][0][i] - K[i] for i in range(s - n + 1, s + 1) if abs(K[i]) < 0.01])
        def forgotten(a, n):
            old = D[a][1][s - n]
            return old / D[a][1][s - 250] if old else None
        def flow(a, n):
            w = range(s - n + 1, s + 1)
            x = [(round(D[a][0][i] - K[i], 12), D[a][2][i]) for i in w]
            return fsum(v if d > 0 else -v if d < 0 else 0.0 for d, v in x) / fsum(v for _, v in x)
        S = part(silent, (125, 250, 375))
        F = part(forgotten, (500, 750, 1000))
        gap = []
        for n in (42, 63, 126):
            gain = pct_rank({a: D[a][1][s] / D[a][1][s - n] for a in U})
            money = pct_rank({a: flow(a, n) for a in U})
            gap.append({a: gain[a] - money[a] for a in U})
        N = pct_rank({a: mean([g[a] for g in gap]) for a in U})
        tide = {}
        for a in U:
            peers = [b for b in sorted(sector) if sector[b] == sector[a] and b != a]
            if peers:
                x = 1.0
                for i in range(s - 62, s + 1):
                    x = x * (1 + mean([D[b][0][i] for b in peers]))
                tide[a] = x
        T = pct_rank(tide)
        score = {a: round((S[a] + F[a] + N[a] + T[a]) / 4 * 100, 6) for a in T}
        after = self.days[s] >= '2024-11-29'
        return ['ENGROH' if a == 'ENGRO' and after else a for a in best(score)]


FORMULAS = (('Version 8', 'version8'), ('EFC-5', 'efc5'), ('Novel 2.0', 'novel'))


def all_months(m, name, first='2014-12', last='2026-11'):
    """one text line per month: signal day, then the five shares in order"""
    out = []
    for i in range(m.n - 1):
        if m.days[i][:7] != m.days[i + 1][:7] and first <= m.days[i][:7] <= last:
            out.append(m.days[i] + ' ' + ' '.join(getattr(m, name)(i)[:5]))
    return out


EXPECTED = {
    'version8': 'c63cb7a7833d13e02671cab029623428813b4b152f527742477cb9964a64a06f',
    'efc5': '9401561141d13c594d55dc3638109889ae34505f0b2ea2d0512251277ce97c07',
    'novel': '4a6065def74e716bccb3940e94e4774d822f8e21d2fdb5fc8bda602b1a379316',
}

if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('picks', 'check'):
        sys.exit(__doc__)
    market = Market(sys.argv[2])
    if sys.argv[1] == 'picks':
        day = sys.argv[3] if len(sys.argv) > 3 else market.days[-1]
        if day not in market.at:
            sys.exit(day + ' is not a trading day in the data')
        print('Signal day', day, '| weather', 'BAD' if market.bad_weather(market.at[day]) else 'GOOD')
        for title, name in FORMULAS:
            r = getattr(market, name)(market.at[day])
            print(title.ljust(10), 'BUY', ' '.join(r[:5]).ljust(36), 'RESERVE', ' '.join(r[5:10]))
    else:
        for title, name in FORMULAS:
            code = hashlib.sha256('\n'.join(all_months(market, name)).encode()).hexdigest()
            print(title.ljust(10), 'PASS' if code == EXPECTED[name] else 'FAIL', code)
