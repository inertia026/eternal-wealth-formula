# Eternal Wealth Formula

Three stock-picking formulas for the Pakistan Stock Exchange, tested against the KSE-100.

**Website: https://inertia026.github.io/eternal-wealth-formula/**

Each month every formula picks 5 shares. The rule is simple: buy on the first trading day, hold for a month, sell all, and buy the next 5.

| Formula | Idea |
|---|---|
| Version 8 | Strong shares. In bad weather, the calmest of them |
| EFC-5 | Big companies that have dropped, once the selling goes quiet |
| Novel 2.0 | Quiet strength in shares that were forgotten for years |

**Editor's Picks** then chooses 5 shares, only from the ones the three formulas picked. It uses points for the numbers, a news check with sources, and red flags. In its test it did as well as the whole group of picked shares, not better.

## What is here

- `docs/`: the website, with the full report
- `three_formulas.py`: the exact rules as one program. Plain Python, no add-ons
- `editor.py`: the rules of Editor's Picks. Its lists and news checks are in `docs/data/editor/`
- `rates.csv`: new State Bank of Pakistan ceiling rates, after the ones inside the program
- `tools/`: builds the web pages
- `notes/`: versions 1 to 8, the editor's test and its news instructions

## Run it

```
python three_formulas.py check DATA_FOLDER
python three_formulas.py picks DATA_FOLDER 2026-11-30
```

The first line must say PASS three times. You need your own copy of the price data, because the data providers do not allow passing it on. The website explains the files.

## Updates

A job runs on the first seven mornings of each month. It publishes the new lists on the 1st, and last month's final result after the first trading day. The editor's news check follows on the 1st, and its list is locked at 15:00 Pakistan time on the first weekday. A list published as final is never changed.

**Research only, not investment advice.** Neither the three formulas nor the editor is proven on future months.
