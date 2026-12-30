# Run log — every backtest, in one place

Started 30 December 2026, after a question on LinkedIn asked how many times the
2013–2020 NAS100 data had been looked at, and the honest answer was that no
record existed.

The research is only as good as what can be reconstructed from it. A result
nobody wrote down cannot be defended later, and cannot be corrected for either.

## The rule

**Log the run on the day it is run, before the result changes anyone's mind.**

One row per run. Including the ones that lost — especially those. A search whose
failures go unrecorded looks far better than it was, because only the survivors
are left to count.

This is the same discipline as
[`../ORB Projects/ORB Volume Breakout Bot/optimisation/TEST_PROTOCOL.md`](../ORB%20Projects/ORB%20Volume%20Breakout%20Bot/optimisation/TEST_PROTOCOL.md)
(14 August 2026), which covered one project. This covers all of them.

## Spent and clean periods

A period is **spent** the moment a decision is made while looking at it. Once
spent it can never again be evidence: results on it measure the search, not the
strategy. Check this table before running anything.

| Bot / idea | Period | Status | Why |
|---|---|---|---|
| NAS100 breakout (NASbot) | 2021-01 → 2026-10 | **SPENT** | settings chosen here; backtest logs in `Cbots/ORB Volume Breakout v3.2 AutoLadder/backtests/` |
| NAS100 breakout (NASbot) | 2013 → 2020 | **SPENT — run count not recorded** | re-tested on cTrader as an extra check after the bot had passed. Number of runs, and whether settings were changed between them, was not logged at the time. Treat as supporting evidence, not as a clean out-of-sample result. |
| Bollinger dip | 2021 → 2026 | **SPENT** | survivor of strategy factory v1 (daily bars, 28 markets, 8,832 variations) |
| Daily mean reversion | 2024 → 2026 | **SPENT** | selection period |
| Pre-FOMC drift | 2021 → 2026 | **SPENT** | selection period |
| Strategy factory v2 (hourly) | not recorded | **SPENT** | 9,504 variations over two periods; ~75 passed, which is roughly chance, so none adopted |
| Anything before 2013, or after the last logged run | — | **CLEAN** | not yet looked at — reserve it |

## Run log

| Date run | Bot / idea | Settings | Period | Trades | Net P/L | PF | Period already spent? | Notes |
|---|---|---|---|---|---|---|---|---|
| not recorded | NAS100 breakout | $500 fixed risk | 2021–2026 | — | +$103,939 | — | became spent | headline backtest; profitable in all 6 years |
| not recorded | NAS100 breakout | size 5 ladder | 2021-01 → 2026-09-28 | — | +$176,800 | — | yes | deepest drawdown ≈ $27,000 |
| not recorded | NAS100 breakout | as live | 2013 → 2020 | — | "held up" | — | was clean at first look | **number of runs not logged** — the gap this file exists to prevent |
| not recorded | Bollinger dip | $200 risk | 2021–2026 | — | +$7,291 | — | became spent | |
| not recorded | Daily mean reversion | $13,000/position | 2024–2026 | — | +$15,003 | — | became spent | 73% win rate |
| not recorded | Pre-FOMC drift | $20,000/index | 2021–2026 | 16/yr | +$4,325 | 2.07 | became spent | 8 meeting days a year |
| 2026-12-10 | NAS100 breakout | size 5 ladder | 2021-01 → 2026-10 | 646 days | +$293,935 | — | yes | entry-time analysis: 627 of 646 entries land at the trading-window open. Longest losing streak 11 days, longest winning streak 4. See `Cbots/ORB Volume Breakout v3.2 AutoLadder/backtests/README.md` |

Rows marked "not recorded" were reconstructed from the research summary on
30 December 2026. Everything from here down gets filled in properly.

Daily Systems' full rules, backtest record and known gaps are now written up in
[`../Vanessa Algo Bots/research/DAILY_SYSTEMS_TEST_PLAN.md`](../Vanessa%20Algo%20Bots/research/DAILY_SYSTEMS_TEST_PLAN.md),
which two other documents had been citing for months without it existing. It
carries one pre-registered test that is on hold.

**Open decision with a deadline — 30 June 2027.** Emergency stops were measured
across 15.4 years of S&P closes: 13 of them, 0.85/year on average, but nine of
sixteen years had none and 2018 alone had five. Episodes cluster roughly every
two years. On that basis no position cap was added. If two or more emergency
stops land within any rolling two trading days before 30 June 2027, the estimate
was wrong and the cap test runs. See section 7 of the test plan.

## Live off-switch rules

Written before each bot went live, so the decision is not made during a bad week.
Recorded here because "what would make you switch one off" turned out to be
another question the answer to which was scattered.

| Bot | Switch-off rule | Where it is written |
|---|---|---|
| Daily mean reversion (DSY-D) | back to demo if the win rate over the last 50 trades drops below 62%, or the drawdown passes about 7% **of the account** (≈$7,000; the backtest's worst was 5.25%, so 7% was set just above it). Reviewed monthly | **confirmed in two places** — `Cbots/Daily Systems/SETTINGS-AND-RESTORE.txt` lines 20–22, and `Cbots/Daily Systems/Daily-Systems-strategy-and-backtest.pdf` p3 |
| NAS100 breakout | **no written off-switch found.** What exists instead is an automatic risk ladder: $104k+ → $500, $98k+ → $400, $95k+ → $300, below $95k → $200, dropping one level after 4 losing days in a row until the next winning day. At $92,975 it is on the bottom rung, $200. Note the backtested day win rate is 36%, so any win-rate floor must be set against that, not a higher number | ladder confirmed in `Vanessa Algo Bots/research/results/NAS100_AddToWinner_Results_trigger0.7_v2.pdf`, §4 |
| Bollinger dip | *none found in the repo* | |
| Pre-FOMC drift | *none found in the repo* | |

## Live results against the backtests

Full breakdown: [`../Vanessa Algo Bots/live/LIVE_REVIEW_2026-12-30.md`](../Vanessa%20Algo%20Bots/live/LIVE_REVIEW_2026-12-30.md)

| Date run | Bot / idea | Period | Trades | Net | Win rate | Notes |
|---|---|---|---|---|---|---|
| 2026-12-30 | Daily mean reversion | 2026-09-30 → 12-24 live | 20 | −$2,978 | 60% | vs 73% backtested. Four disaster stops in two days, 19–20 Nov, on correlated index positions. Below the 62% rule but on ~20 trades, not the 50 the rule specifies |
| 2026-12-30 | NASbot | 2026-09-30 → 12-24 live | 40 | −$1,460 | 25% of days | vs 36% backtested. 9-day losing streak against a backtest max of 11. Risk ladder de-risking correctly, 6.66 → 4.16 lots |
| 2026-12-30 | Bollinger dip | 2026-09-30 → 12-24 live | 11 | +$421 | 73% | matches backtest |
| 2026-12-30 | Pre-FOMC drift | 2026-09-30 → 12-24 live | 4 | +$173 | 75% | matches backtest |
| 2026-12-30 | NASbot | 2021-01 → 2026-10 backtest | 646 days | — | 36% of days | cold-start drawdown study: median start date reaches −5.2R below its opening balance, 21% reach −10R, 4.6% reach −17.6R, worst ever −27R |

Account: $100,000 → **$92,975.89**. Peak $99,992.99 on 15 November. No bot has
breached a written rule.

A bot that breaks its rule goes back to demo, not in the bin.
