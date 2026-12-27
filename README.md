# 12 quant formulas in one small file

![12 quant formulas](cover.png)

Banks pay people a lot for these 12 lines. Here they are in Python, with real Bitcoin prices.

## Run it

You need Python. Nothing else to install, no account, no key.

1. Download this folder (green **Code** button, then **Download ZIP**)
2. Open a terminal in it
3. Type `python formulas.py`

```
$ python formulas.py

3,415 days, last price $46,800.00 on 2026-12-22

 1. Bet size    risk / stop              $50 / 5% = $1,000
 2. Wipe-out    100 / leverage           10x dies at a 10% fall
 3. Comeback    100 / what is left       -50% needs x2, -80% needs x5
 4. Break even  loss / (loss + win)      lose 10, win 30: right 25% of the time
 5. Fee eater   0.998 ^ trades           365 trades leave 48%
 6. Worst drop  low / top - 1            -83% in this file
 7. Edge        wins - losses            40% x 30 - 60% x 10 = +6
 8. Kelly bet   edge / win               the same trade: bet 20%
 9. Year swing  day move x root of 365   56% (last 90 days)
10. Sharpe      gain / swings            0.29 (last 3 years)
11. How weird   (now - avg) / swing      +0.09 (last 20 days)
12. Doubling    72 / % a year            12% a year doubles in 6 years
```

## Start with these 3

| Formula | The question it answers |
|---|---|
| **Bet size** = what you can lose ÷ stop | How many dollars may I buy? |
| **Wipe-out** = 100 ÷ leverage | Which fall takes everything? |
| **Comeback** = 100 ÷ what is left | How hard is the way back? |

## Your own prices

`python formulas.py my.csv` with the columns `date,open,high,low,close`.

Or paste one function into Claude Code: *"Explain this formula like I'm 12. Then use it on my last 10 trades."*

Made with Claude Code by [@EnthusiastXBT](https://x.com/EnthusiastXBT).
