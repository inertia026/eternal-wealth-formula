# Eternal Wealth Formula 1.0

**Status: promising, not proven.** It passed 4 of its 5 test conditions and narrowly missed the fifth. It loses money when the market falls.
Tested 26 December 2026. This is research, not investment advice.

## The formula

t = the last trading day of the week. P = closing price adjusted for splits and bonus shares. All windows count trading days.

1. **Group.** Take shares with at least 250 days of prices that traded on at least 15 of the last 20 days.
   Keep the 35 with the highest average of (closing price x volume) over days t-119 to t.
2. **Strength:** M = P(t-21) / P(t-252) - 1
3. **Nearness to the year's high:** H = P(t) / highest closing price of the last 252 days - 1
4. **Score** = pct_rank(M) + pct_rank(H). pct_rank is the share's place within the 35, from 0 (lowest) to 1 (highest).
5. **Four equal accounts.** Each week renew only one account, in turn. So each account is renewed every 4 weeks.
6. **Renewing an account:** keep a share it holds if the share's rank is 15 or better. Fill up to 10 shares with the best-ranked others.
   Put 10% of that account in each. Sell the rest. Do not buy a share that is locked at its upper price limit.
7. **Trade** on the first session of the next week. Always stay invested: every rule for moving to cash made results worse.

Example of a score: M is 7th lowest of 35 (0.20) and H is the 35th, the highest (1.00). Score = 1.20.

## Results (0.2% fee on each purchase and sale, dividends not counted)

| Years | Role | Formula, a year | All 35 equally, a year | Worst fall, formula | Worst fall, 35 |
|---|---|---|---|---|---|
| 2010-2016 | used to build it | +34.7% | +21.1% | -23% | -23% |
| 2017-2020 | unseen check | +2.6% | -4.1% | -54% | -61% |
| 2021-Feb 2025 | unseen exam, opened once | +27.3% | +15.3% | -25% | -40% |
| Mar 2025-Dec 2026 | seen earlier, proves nothing | +9.6% | +5.9% | -33% | -30% |

**2026 was bad:** -31% against -23% for the group.

| Condition, written before the test | Result |
|---|---|
| Earns more than the 35 in the exam years | Pass: +12.0 points a year |
| t-value above 2, check and exam together | **Missed: 1.97** |
| Beats the 35 in at least 3 of 4 exam years | Pass: 3 (not 2023) |
| Largest fall not worse than the 35's | Pass: -25% against -40% |
| Still wins at 0.5% per trade | Pass: 25.5% against 14.4% |

- All 9 neighbouring settings also beat the group in the check years and in the exam years.
- 237 random selections run with the same rules on the unseen years: none did as well.
- **Weekly goal (+1% in 80% of weeks): not reached.** The formula made +1% or more in about 41% of weeks.

## Limits
- Most of the 128 companies in the older data survived until today. That raises the figures for the formula and for the group.
- Only closing prices were available for most companies, so trades are simulated at the close.
- Price moves beyond the exchange's daily limits were counted as 0, because they are splits, bonus shares, large dividends or errors.
- Capital gains tax, and the price effect of large orders, are not included.
- 8 shares did better than 10 in the exam. That was seen afterwards, so it may not be used to change the formula.

Code: `phase2b/final.py`. Rules and full log: `phase2b/PROTOCOL.md`.
