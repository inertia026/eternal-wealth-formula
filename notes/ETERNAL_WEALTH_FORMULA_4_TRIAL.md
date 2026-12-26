# Eternal Wealth Formula 4 (trial): version 3 plus the interest rate

**Status: trial. It passed four of five marks. It missed the luck mark (11.7%, limit 5%). Version 3 stays the official formula.** Research, not investment advice.

Steps 1 to 5 and 7 are the same as in `ETERNAL_WEALTH_FORMULA_3.md` (50 most traded, score = pct_rank(M) + pct_rank(H), 10 shares, keep to rank 20, trade on the first trading day of the month).

**Step 6, new.** t = last trading day of the month. V = number of true: I(t) > I(t-63), I(t) > I(t-126), I(t) > I(t-252), with I the index of the 50 shares.
r = State Bank of Pakistan reverse repo (ceiling) rate in force; official table: sbp.org.pk, "OVR Repo History". The policy rate gives the same direction since 2015.
- r(t) < r(t-126): invested = 100%
- r(t) = r(t-126): invested = 50% + 16.7% x V
- r(t) > r(t-126): invested = 0.75 x (50% + 16.7% x V)

**Step 8, new.** Money not in shares goes into a money market fund instead of earning nothing.

| 2003-2026, 0.2% fees, average of 20 trading days | Version 4 (trial) | Version 3 | 50 most traded |
|---|---|---|---|
| A year | 28.0% | 25.7% | 17.3% |
| of which the rate rule / interest on cash | +0.7 / +1.6 | | |
| Return/risk | 1.28 | 1.17 | 0.76 |
| Largest fall | -36% | -44% | -62% |
| 2026 | -16% | -21% | -15% |

Log and all ten variables tried: `phase4x/PROTOCOL.md`. Code: `phase4x/xlib.py`, `phase4x/rate.py`. Data: `phase4x/rates.csv`, `phase4x/oil.csv`.
