# Eternal Wealth Formula 3 (monthly)

**Status: passed seven tests written in advance, on years mostly seen before. Not tested live.** Versions 1.0 and 2 are kept unchanged.
Research, not investment advice.

## The formula
t = last trading day of the month. P = closing price adjusted for splits and bonus shares. All windows count trading days.
1. **Group:** the 50 shares with the highest average (P x volume) over t-119 to t, from shares with at least 250 days of prices that traded on at least 15 of the last 20 days.
2. **M** = P(t-21) / P(t-252) - 1
3. **H** = P(t) / highest closing P of the last 252 days - 1
4. **Score** = pct_rank(M) + pct_rank(H), ranked from 0 to 1 within the 50.
5. **Hold 10 shares** in one account. Keep a share while its rank is 20 or better (at most 10, best first). Fill free places with the best-ranked others.
6. **Safety rule:** link the average daily change of the 50 shares into an index I.
   Money invested = 50% + 16.7% for each yes: I(t) > I(t-63)? I(t) > I(t-126)? I(t) > I(t-252)? Split it equally over the 10 shares; the rest is cash.
7. **Trade** once, on the first trading day of the next month. Do not buy at the upper price limit; a share at the lower limit cannot be sold. Do nothing until the next month.

**Changed from version 2:** monthly instead of weekly, one account instead of four, keep to rank 20 instead of 15.

## Results, 0.2% fee per trade (version 3 and the group: average of 20 possible trading days of the month)
| Years | Version 3 | Version 2 | 50 most traded | Worst fall: V3 / V2 / 50 |
|---|---|---|---|---|
| 2003-2008 | +30.3% | +28.1% | +16.6% | -42% / -44% / -55% |
| 2009 | +35.7% | +27.7% | **+68.4%** | -11% / -12% / -12% |
| 2010-2016 | +31.1% | +32.5% | +25.0% | -23% / -22% / -23% |
| 2017-2020 | +9.1% | +10.2% | -1.2% | -37% / -35% / -59% |
| 2021-2026 | +25.2% | +27.0% | +15.9% | -28% / -32% / -38% |
| **All** | **+25.7%** | **+25.9%** | **+17.3%** | -44% / -47% / -62% |

**2026 (first trading day of each month): -29%**, 50 shares -15%. Average of 20 trading days: -21%.

Fees a year: 0.7% against 1.2% for version 2 (with 0.5% per trade: 1.7% against 2.9%).
Luck tests and weak points: `phase3m/PROTOCOL.md`. Code: `phase3m/msim.py`, `phase3m/luck.py`.
