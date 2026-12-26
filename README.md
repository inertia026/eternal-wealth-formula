# Eternal Wealth Formula

Three stock-picking formulas for the Pakistan Stock Exchange, tested against the KSE-100.

**Website: https://inertia026.github.io/eternal-wealth-formula/**

Each month every formula picks 5 shares. The rule is simple: buy on the first trading day, hold for a month, sell all, and buy the next 5.

| Formula | Idea |
|---|---|
| Version 8 | Strong shares. In bad weather, the calmest of them |
| EFC-5 | Big companies that have dropped, once the selling goes quiet |
| Novel 2.0 | Quiet strength in shares that were forgotten for years |

## What is here

- `docs/`: the website, with the full report
- `three_formulas.py`: the exact rules as one program. Plain Python, no add-ons
- `rates.csv`: new State Bank of Pakistan ceiling rates, after the ones inside the program
- `tools/`: builds the web pages
- `notes/`: versions 1 to 8

## Run it

```
python three_formulas.py check DATA_FOLDER
python three_formulas.py picks DATA_FOLDER 2026-11-30
```

The first line must say PASS three times. You need your own copy of the price data, because the data providers do not allow passing it on. The website explains the files.

## Updates

A job runs on the first seven mornings of each month. It publishes the new lists on the 1st, and last month's final result after the first trading day. A list published as final is never changed.

**Research only, not investment advice.** None of the three formulas is proven on future months.
