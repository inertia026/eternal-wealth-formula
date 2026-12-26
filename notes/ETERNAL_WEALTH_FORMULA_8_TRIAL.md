# Eternal Wealth Formula 8 (trial): version 7 plus the market weather

**Status: trial.** Trading rules of the user: 5 shares, bought on the first trading day of the month, held one month, all sold. Always fully invested. Compared with the KSE-100. Research, not investment advice.

s = last trading day of the month. Everything is measured at the close of s. R = daily change of a share, K = KSE-100.

1. **Group:** the 50 most traded shares (average close x volume of 120 days, at least 250 days of history, traded on at least 15 of the last 20 days).
2. **Strength score:** pct_rank(M) + pct_rank(H) + pct_rank(A). M = P(s-21) / P(s-252) - 1. H = P(s) / highest price of 252 days - 1. A = sum over sessions j-1, j, j+1 of (R - average R of the 50), j = session of the last "Financial Results" notice, valid 70 sessions; no valid A = 0.5.
3. **Weather is bad if** (a) the State Bank ceiling (reverse repo) rate is higher than 126 sessions ago, or (b) the alarm is on: it goes on when K closes 5% or more under its highest close of 21 sessions, and off when K closes above its 21-day average.
4. **Good weather:** buy the 5 highest strength scores.
   **Bad weather:** take the 15 highest strength scores and buy the 5 calmest. Calm score = average pct_rank among the 50 of:
   - minus the standard deviation of R, 120 sessions
   - minus the beta of R to the average R of the 50, 120 sessions
   - the average R on days when K fell, 252 sessions
   - minus the beta of R to K, only days when K fell, 252 sessions
5. First trading day of the month: sell all, buy the 5 at equal amounts. A share locked at its upper limit is replaced by the next one; one locked at its lower limit is sold as soon as possible. Hold until the next first trading day.

Log: `phase8d/PROTOCOL.md`. Code: `phase8d/v8.py` (`sc8`), `phase8d/cache.py` (`feats`), `phase7s/slib.py`.
