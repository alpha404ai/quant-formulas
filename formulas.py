"""12 formulas that traders use. Each one is one line of maths.

python formulas.py            all 12 with real Bitcoin prices
python formulas.py my.csv     your own prices: date,open,high,low,close
"""
import csv, math, sys
from statistics import mean, stdev


def bet_size(risk, stop):              return risk / stop                       # $50 / 5% = $1,000
def wipe_out(leverage):                return 100 / leverage                    # 10x dies at a 10% fall
def comeback(fall):                    return 1 / (1 - fall)                    # -50% needs x2
def break_even(loss, win):             return loss / (loss + win)               # how often you must be right
def after_fees(trades, fee=0.002):     return (1 - fee) ** trades               # what is left of your money
def worst_drop(prices):
    top, worst = prices[0], 0
    for p in prices:
        top = max(top, p)
        worst = min(worst, p / top - 1)
    return worst
def edge(win_rate, win, loss):         return win_rate * win - (1 - win_rate) * loss
def kelly(win_rate, win, loss):        return max(0, edge(win_rate, win, loss) / win)
def moves(prices):                     return [b / a - 1 for a, b in zip(prices, prices[1:])]
def year_swing(prices):                return stdev(moves(prices)) * math.sqrt(365)
def sharpe(prices):                    return mean(moves(prices)) / stdev(moves(prices)) * math.sqrt(365)
def how_weird(prices, days=20):        return (prices[-1] - mean(prices[-days:])) / stdev(prices[-days:])
def doubling(percent_a_year):          return 72 / percent_a_year


def load(path):
    with open(path, encoding="utf-8") as f:
        return [(r["date"], float(r["close"])) for r in csv.DictReader(f)]


if __name__ == "__main__":
    rows = load(sys.argv[1] if len(sys.argv) > 1 else "btc.csv")
    close = [c for _, c in rows]
    print(f"{len(rows):,} days, last price ${close[-1]:,.2f} on {rows[-1][0]}\n")
    lines = [
        ("Bet size",    "risk / stop",             f"$50 / 5% = ${bet_size(50, .05):,.0f}"),
        ("Wipe-out",    "100 / leverage",          f"10x dies at a {wipe_out(10):.0f}% fall"),
        ("Comeback",    "100 / what is left",      f"-50% needs x{comeback(.5):.0f}, -80% needs x{comeback(.8):.0f}"),
        ("Break even",  "loss / (loss + win)",     f"lose 10, win 30: right {break_even(10, 30):.0%} of the time"),
        ("Fee eater",   "0.998 ^ trades",          f"365 trades leave {after_fees(365):.0%}"),
        ("Worst drop",  "low / top - 1",           f"{worst_drop(close):.0%} in this file"),
        ("Edge",        "wins - losses",           f"40% x 30 - 60% x 10 = {edge(.4, 30, 10):+.0f}"),
        ("Kelly bet",   "edge / win",              f"the same trade: bet {kelly(.4, 30, 10):.0%}"),
        ("Year swing",  "day move x root of 365",  f"{year_swing(close[-91:]):.0%} (last 90 days)"),
        ("Sharpe",      "gain / swings",           f"{sharpe(close[-1096:]):.2f} (last 3 years)"),
        ("How weird",   "(now - avg) / swing",     f"{how_weird(close):+.2f} (last 20 days)"),
        ("Doubling",    "72 / % a year",           f"12% a year doubles in {doubling(12):.0f} years"),
    ]
    for i, (name, formula, value) in enumerate(lines, 1):
        print(f"{i:>2}. {name:<11} {formula:<24} {value}")
