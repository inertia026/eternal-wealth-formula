# Eternal Wealth Formula 5 (trial): version 4 plus the results-day reaction, 5 companies

**Status: trial.** Better than version 4 on average since June 2021, but it misses the luck mark (9%, limit 5%), most of the gain came in 2024, and results dates before 2021 are not available. Research, not investment advice.

Everything as in `ETERNAL_WEALTH_FORMULA_4_TRIAL.md` with K = 5 (keep to rank 10), except the score:

score = pct_rank(M) + pct_rank(H) + **pct_rank(A)**, among the 50 most traded shares

**A, results-day move.** j = session on which the company's last "Financial Results" notice was posted (the next session if posted on a closed day).
A = sum over sessions j-1, j, j+1 of (daily change of the share - average daily change of the 50 shares).
Known from the close of session j+1, valid for 70 sessions. pct_rank among the shares with a valid A; without one the rank is 0.5.

Tested and rejected: `phase5n/PROTOCOL.md` (about 45 ideas and combinations). Code: `phase5n/nlib.py`, `phase5n/v5.py`.
