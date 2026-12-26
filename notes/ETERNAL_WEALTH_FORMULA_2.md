# Eternal Wealth Formula 2

**Status: passed its exam on 2003-2008, years it had never seen. Not yet tested live.** Version 1.0 is preserved in `ETERNAL_WEALTH_FORMULA.md`.
Research, not investment advice.

## The formula
t = last trading day of the week. P = closing price adjusted for splits and bonus shares. All windows count trading days.

1. **Group:** the **50** shares with the highest average (P x volume) over t-119 to t, from shares with at least 250 days of prices that traded on at least 15 of the last 20 days.
2. **M** = P(t-21) / P(t-252) - 1
3. **H** = P(t) / highest closing P of the last 252 days - 1
4. **Score** = pct_rank(M) + pct_rank(H), ranked from 0 to 1 within the 50.
5. **Four equal accounts,** one renewed each week in turn. A renewed account keeps its shares ranked 15 or better, fills up to 10 shares with the best-ranked others, 10% each.
   Do not buy at the upper price limit; a share at the lower limit cannot be sold.
6. **Safety rule, checked every week for all accounts:** link the average daily change of the group's 50 shares into an index I.
   Money invested = 50% + 16.7% for each yes: I(t) > I(t-63)? I(t) > I(t-126)? I(t) > I(t-252)? The rest stays in cash.
7. **Trade** on the first session of the next week.

**New compared with 1.0:** 50 shares instead of 35 in step 1, and the safety rule in step 6.

## Results (0.2% fee per trade; dividends, taxes and interest on cash not counted)

| Years | Role | Version 2 | Version 1.0 | 35 most traded | Worst fall: V2 / 1.0 / 35 |
|---|---|---|---|---|---|
| 2003-2008 | **unseen exam** | **+28.1%** | +26.8% | +15.5% | -44% / -61% / -60% |
| 2010-2016 | used to build | +31.1% | +34.6% | +22.7% | -22% / -25% / -23% |
| 2017-2020 | used to build | +10.7% | +3.8% | -2.1% | -35% / -53% / -60% |
| 2021-2026 | used to build | +27.7% | +23.0% | +13.8% | -32% / -33% / -40% |

- Beat the 35 shares in 17 of 23 calendar years. It lost money in 4 years (2008, 2011, 2022, 2026), 1.0 in 7, the 35 in 9.
- **Weekly goal not reached:** +1% or more in about 40% of weeks.
- **2026: -29%,** against -23% for the 35 shares. The safety rule did not help against a sudden fall.
- The higher return over 1.0 can be luck. The lower risk is the real improvement.
- Limits as in 1.0: mostly surviving companies, closing prices only, no taxes. 2009 was not tested.

Code: `phase2c/lab.py`, `phase2c/exam.py`. Log: `phase2c/PROTOCOL.md`.
