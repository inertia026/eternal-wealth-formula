# Eternal Wealth Formula 6 (trial): version 5 plus a market alarm, 5 companies

**Status: trial.** Smaller falls than version 5 with about the same return. Misses the luck mark (11%, limit 5%). Compared with the KSE-100. Research, not investment advice.

Everything as in `ETERNAL_WEALTH_FORMULA_5_TRIAL.md`, plus the alarm. K = closing value of the KSE-100.
- **On** at the first close with K <= 0.95 x highest close of the last 21 sessions (today included).
- **Off** at the first close with K > average close of the last 21 sessions and K > 0.95 x that highest close.
- While on: part in shares = 0.5 x the part from version 4 (interest rate table).
- Look on the monthly trading date and every 5th session after it, using the close of the day before. If the alarm changed, cut or raise all 5 holdings together. The choice of shares does not change between monthly dates.
- The rest is in a money market fund.

Tested and rejected: `phase6m/PROTOCOL.md`. Code: `phase6m/plib.py` (`D5f`), `phase6m/v6.py`.
