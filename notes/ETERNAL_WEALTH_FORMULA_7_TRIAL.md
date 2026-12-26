# Eternal Wealth Formula 7 (trial): 5 shares, one month, sell all

**Status: trial.** Built on the user's own trading rules. Compared with the KSE-100. Research, not investment advice.

1. t = last trading day of the month. Group: the 50 most traded shares (average close x volume of 120 days, at least 250 days of history, traded on at least 15 of the last 20 days).
2. M = P(t-21) / P(t-252) - 1. H = P(t) / highest price of 252 days - 1.
   A = sum over sessions j-1, j, j+1 of (daily change of the share - average daily change of the 50), j = session of the last "Financial Results" notice; valid for 70 sessions.
3. score = pct_rank(M) + pct_rank(H) + pct_rank(A) among the 50; a share without a valid A gets 0.5 for it.
4. First trading day of the next month: sell all, buy the 5 highest scores with equal amounts. A share locked at its upper limit is replaced by the next one; a share locked at its lower limit is sold as soon as possible.
5. Hold until the first trading day of the following month. Repeat.

No cash part, no interest rate rule, no alarm. Log: `phase7s/PROTOCOL.md`. Code: `phase7s/slib.py`, `phase7s/v7.py`.
