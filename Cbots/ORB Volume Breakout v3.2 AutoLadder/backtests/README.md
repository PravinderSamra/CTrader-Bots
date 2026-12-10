# ORB v3.2 backtests — 1 November 2026

Four runs, all cTrader server tick data, US100.cash m1, commission 0, the
`.cbotset` in the folder above.

The two full-window logs are gzipped (3.9 MB each raw). `parse_orb_log.py`
reads any of them:

```
python3 parse_orb_log.py "2026-10 October from 96504 (live-comparison run).log"
gzip -dc "...Size 5.log.gz" > /tmp/s5.log && python3 parse_orb_log.py /tmp/s5.log
```

It keys on the bot's own `TRADE ENTERED` / `POSITION CLOSED` lines (this bot
prints no `H|` history block) and on the daily `L|` risk-ladder line.

## Run 1 — October 2026 against live

Started at **$96,504**, the account's real balance on 1 October, because the
risk ladder is balance-driven: starting at $100,000 picks the $650 rung where
live was on $400, and the position sizes would not have matched.

| | |
|---|---|
| backtest | **−2,055.20** |
| live (from the account History) | **−1,996.99** |
| gap | **$58**, 2.9% |
| mean per-day difference, 9 shared days | **3.9 points** |

**The backtest lost money in October too, slightly more than live did.** No
execution leak, no slippage problem. This is the live-execution validation the
strategy document said was still outstanding, and it passes.

Three days do not line up: 01/10 the backtest traded and live did not, 15/10
live traded and the backtest did not, 16/10 the backtest ran two legs to live's
one. They roughly cancel. Unexplained, worth a look, not a leak.

The first run (from $100,000) is kept for comparison: identical pips, different
position sizes, net −2,228.78.

## Runs 2 and 3 — full window, Size 5 against Size 4

1 Jan 2021 – 30 Oct 2026, $100,000 start, compounding. One parameter differs:
`AddSizeMultiplier` 5.0 vs 4.0. Verified on the first trade of the run —
2021-01-04 adds vol 11.01 against 8.81, a ratio of exactly 5/4.

| | Size 5 (live) | Size 4 |
|---|---|---|
| ending balance | $393,935.57 | $372,605.75 |
| return | +294% | +273% |
| trades closed | 1,013 | 1,023 |
| legs profitable | 43% | 43% |
| deepest balance drawdown | $34,771 | $31,297 |
| **return ÷ drawdown** | **8.45** | **8.71** |

Size 5 earns **7.8% more profit for 11.1% more drawdown**, so risk-adjusted it
is slightly behind Size 4.

Neither path ever dipped below the $100,000 start, so the FTMO floor was never
approached — but that is one path, and it opened with a winning stretch. The
one-pager's resampled floor odds (0.6% at Size 4, 1.2% at Size 5) remain the
better estimate, and both were computed on $10,000 of headroom.

"43% of legs profitable" and the one-pager's "35–36% win rate" are not in
conflict: this counts legs, the one-pager counts days.

---

# Why every entry lands at 10:00 New York — 10 December 2026

Vanessa noticed the bot only ever seems to enter at 15:00 UK time and asked
whether the volume filter needed adjusting. It does not. Measured across the
Size 5 full-window log, 2021-01 to 2026-10.

## It is the trading window, not the volume filter

From the live `.cbotset`, both time zones set to America/New_York:

| Setting | NY | UK |
|---|---|---|
| Range start | 02:00 | 07:00 |
| Range end / lock | 09:30 | 14:30 |
| **Trading start** | **10:00** | **15:00** |
| Kill switch | 11:00 | 16:00 |

Entries are forbidden before 10:00 NY and the kill switch stops them an hour
later. With `EnableCatchUpEntry` true and `CatchUpRequiresConfirmationBars`
false, any range already broken during the 30-minute blackout is taken the
instant the window opens — at `HH:00:00.415`, the timer firing, not a bar.

Entry times in the log are UTC, so the same moment reads 14:00 in summer and
15:00 in winter:

```
14:00 UTC   416    ████████████████████████████████████████████████
14:10         3
14:30         6
14:40         5
15:00 UTC   211    ██████████████████████████
15:10         1
15:20         1
15:30         1
15:40         2
```

**624 catch-up entries against 22 genuine in-window breakouts.**

## Do not switch catch-up off

| | Days | Net | Avg/day | Win % |
|---|---|---|---|---|
| Catch-up at window open | 624 | **+$291,030** | +$466 | 36% |
| In-window breakout | 22 | +$2,905 | +$132 | 45% |

The catch-up entries are the strategy. Disabling catch-up to "fix" the
clustering would delete 97% of the trades and all of the profit. The 22
in-window days are too small a sample to read anything into.

The 36% day win rate matches the strategy one-pager's 35-36% computed by a
different route, so the log parse is sound.

## What the distribution actually looks like

**Median day −$1,208. Average day +$466.** More than half of all days lose
over twelve hundred dollars and the winners pay for every one of them. That is
the add-to-winner ladder working as designed, not a fault.

| | |
|---|---|
| Longest losing streak | **11 days** |
| Longest winning streak | **4 days** |
| Best day | 2025-11-06, +$11,528 |
| Worst day | 2022-12-14, −$3,535 |

Losing streaks over the six years: 97 ran 2+ days, 24 ran 5+, 5 ran 8+.

```
 2 days in a row   x38
 3 days in a row   x23
 4 days in a row   x12
 5 days in a row   x6
 6 days in a row   x9
 7 days in a row   x4
 8 days in a row   x1
 9 days in a row   x1
10 days in a row   x2
11 days in a row   x1
```

**Six years, +294%, and it never once won five days in a row.** The return does
not come from winning streaks. It comes from a single +$11,528 day paying for
the eleven −$1,200 days around it. Two losing days in a row is the most common
thing this system does — it happened 97 times.

Scripts used are in the session scratchpad only; the parse keys on the same
`TRADE ENTERED` / `POSITION CLOSED` lines as `parse_orb_log.py`, grouping legs
by label into days.
