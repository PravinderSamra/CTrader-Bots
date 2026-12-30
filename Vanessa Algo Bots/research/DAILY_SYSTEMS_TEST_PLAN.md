# Daily Systems (strategies A and D) — rules and test record

**Reconstructed 30 December 2026. This is not a pre-registered plan.**

The one-pager `Cbots/Daily Systems/Daily-Systems-strategy-and-backtest.pdf`
cites this file as holding the full rules, and `Vanessa Algo Bots/README.md`
cites it too, but it was never written. The bot went live in autumn 2026 and
has been trading on the FTMO account since October.

Everything in sections 1–5 is reconstructed after the fact from the one-pager,
`Cbots/Daily Systems/SETTINGS-AND-RESTORE.txt` (21 October 2026) and the live
trade record. **The pass mark that was actually used before the backtest was run
is not recorded anywhere and could not be recovered.** Treat the backtest below
as a result, not as a passed test. Section 6 is a genuine pre-registration and
is marked as such.

## 1. What it trades

Two "buy the dip in an uptrend" strategies, run separately on **US500, US100,
US30, GER40 and XAUUSD**. Long only.

Six systems were built (A–F). **Two are live; B, C, E and F are off.** Counting
the four that were built and rejected matters when judging the two that
survived.

### System A — mean reversion

Buy at the daily close when all three hold:

1. The close is below its 5-day average.
2. The drop below that average is more than **2.5×** the average gap of the last
   20 days.
3. The close is above its **200-day average**.

Sell at the first daily close back above the 5-day average, or after **4 days**,
whichever comes first.

### System D — RSI(2)

Buy when **RSI(2) < 20** and the close is above its 200-day average.

Sell when **RSI(2) > 70**, typically 2–5 days later.

### Exits

- **No fixed take profit.** The sell rules do that job.
- **Emergency stop** on every trade: **3× the 20-day average daily range** below
  entry, usually 4–6% away. A safety net, not the normal exit.

## 2. Sizing and safety

| Setting | Value |
|---|---|
| Notional per position | **$13,000** (moves ~$130 per 1% market move) |
| Max notional multiple | 1.5 × balance across all open positions |
| Cat ATR | 3.0 |
| Daily guard | down **$2,000** on the day → close everything, stop until tomorrow |
| Flat over weekend | Yes — close Friday 15:30 NY, reopen Monday same size and stop |
| Delay minutes | 60 (orders go in ~11pm UK, an hour after FTMO's daily bar opens) |

Expected per-trade outcomes at this size: average win **+$160 to +$220**,
average loss **−$270 to −$300**, emergency stop **−$500 to −$800**.

## 3. The backtest

Jan 2024 – Oct 2026, final settings, real tick data, $100,000 account:

| | |
|---|---|
| Net | **+$15,003** |
| Win rate | **73%** |
| Worst drawdown | **5.25%** |
| Worst day | **−$2,009** (daily guard fired) |
| 2024 / 2025 / 2026 to Oct | +$3.7k / +$5.5k / +$6.1k |

v1.4 re-run, 15 October 2026, same period, commission 30: **+$15,346**,
identical trades, max equity drawdown 5.18%. Split: system D **$11,674**,
system A **$3,671**.

## 4. Switch-off rule

> Back to demo if the win rate over the last 50 trades drops below **62%**, or
> the drawdown passes about **7%**. Reviewed monthly.

The 7% is **account-scale** — the same page quotes the backtest's worst drawdown
as 5.25% of a $100,000 account, so 7% sits just above it: about **$7,000**.

This is the bot's own drawdown, not the account's. The distinction matters: on
30 December 2026 the account was down 7.02% while this bot was down about 3%, so
the two readings give opposite answers.

## 5. Live record, 30 September – 24 December 2026

| | Trades | Net | Win rate |
|---|---|---|---|
| DSY-D | 16 | **−$2,954** | 56% |
| DSY-A | 4 | −$24 | 75% |
| Both | 20 | −$2,978 | 60% |

**Neither limb of the switch-off rule is breached.** The win rate is below 62%
but on 16 trades, not the 50 the rule specifies; 56% against 73% backtested is
about 1.5 standard errors. The drawdown is roughly 3% against a 7% threshold.

**Everything else behaved to specification.** Six emergency stops fired between
16 October and 20 November at −$586, −$790, −$651, −$688, −$705 and −$600 —
every one inside the documented −$500 to −$800. The worst live day, 20 November,
was **−$1,993** against a backtested worst of **−$2,009**.

## 6. Known gaps

**6.1 Consecutive days are uncontrolled.** The daily guard caps one session and
worked — 20 November came within $7 of firing it. Nothing in the system looks
across days. 19 and 20 November were −$651 and −$1,993 back to back.

**6.2 The basket is correlated with itself.** The bot can hold five index
positions at once, which fall together. The research established low correlation
*between* this bot and the NASbot (−0.01), and that held. Correlation was never
measured *within* this bot. The size cap does not help: 1.5× balance allows
about eleven positions at $13,000, so at five it never binds. It limits size,
not sameness.

**6.3 The backtest window contains almost no instances of the failure mode.**
The 200-day filter means the bot never trades a bear market, so its weak point
is a sharp multi-day fall *from above* the 200-day average. Jan 2024 – Oct 2026
was a strong bull run and contains essentially one such event — early August
2024, which produced the −$2,009 worst day. November 2026 is the second, and it
happened live.

Measured, 30 December 2026. Both systems simulated on **15.4 years of S&P 500
daily closes** (2011-05 to 2026-09, from `data/squeezemetrics_dix_gex.csv`),
emergency stop set at 5% below entry — the midpoint of the one-pager's "usually
4–6%". Script: `scripts/count_daily_systems_stops.py`.

| | |
|---|---|
| Trades | 275 |
| Emergency stops | **13** (about 1 in 20 trades) |
| Average | **0.85 per year** |

The average is the least useful figure, because of the distribution:

```
2012: 1   2015: 1   2018: 5   2020: 3   2022: 1   2025: 1   2026: 1
```

**Nine of the sixteen years had none at all.** They do not arrive once or twice
a year; they arrive in bad patches a couple of years apart, with long clear
stretches between. At a 4% stop the count is 18 (1.17/yr), at 6% it is 10
(0.65/yr) — the shape is the same at every threshold.

That is one market. The bot runs five, four of them indices that fall together,
so a single market-wide episode produces several stops at once. 19–20 November
was exactly that. **Counting episodes rather than stops: roughly one every two
years.**

Against that, the Jan 2024 – Oct 2026 validation window contains close to none —
zero at a 5% stop, one at 4%, matching the single daily-guard day of 5 August
2024 the one-pager records. The bot was validated over a stretch that barely
contained its own worst case. Not a corner cut; 2024–26 simply did not have many.

Caveats: the S&P stands in for all five markets, closes only, and a flat 5% stop
approximates the 3×ADR(20) rule. It estimates the frequency, it does not replay
the bot. The November 2026 event is not in it — the data ends in September.

## 7. Decision, 30 December 2026: no change, with a trigger

Vanessa's call, recorded before the next event rather than during it.

**The cap is not being added.** At roughly one episode every two years, a
permanent cap would cost profit every year to insure against something that
mostly does not happen. The November cluster is accepted as the price of the
edge.

**Trigger.** If **two or more emergency stops land within any rolling two
trading days** before **30 June 2027**, that is a second episode inside six
months, the "once every two years" estimate is wrong, and the cap test in
section 8 runs.

**Accepted risk, stated explicitly.** The current FTMO challenge may be lost.
With $2,975 of headroom on 30 December and a cluster costing about $2,650, one
more episode would take most of what is left. The trigger would therefore most
likely fire *after* the challenge had already gone, not in time to save it. That
is understood and accepted: the trigger protects the strategy for the next
account, not this one.

## 8. Cap test — PRE-REGISTERED, on hold pending the section 7 trigger

Written 30 December 2026, before any results are seen.

**Hypothesis.** Capping simultaneous open positions reduces the worst two-day
loss by more than it reduces net profit.

**Change under test.** A maximum of **N** open positions at any time, N ∈ {2, 3,
4}, new signals beyond the cap skipped rather than resized. Current behaviour
(no cap) is the control.

**Data.** Jan 2024 – **31 October 2026**. November and December 2026 are
**excluded**: they generated this hypothesis and cannot also confirm it.

**Pass criteria — to be agreed and frozen before the run.** Proposed:

1. Worst rolling two-day loss falls by **≥ 30%** against the control; **and**
2. net profit stays positive and within **25%** of the control; **and**
3. every calendar year remains positive.

A cap that passes on one value of N but not its neighbours is a fluke of the
grid, not a finding — all three values get reported.

**If it passes**, the change is still not made during a drawdown. It waits for
the account to recover or the bot to go back to demo, whichever comes first.

**If it fails**, that is a real result and gets recorded here. It would mean the
November cluster was the price of the edge rather than a flaw in it.

---

Logged in [`../../Vanessa/RUN-LOG.md`](../../Vanessa/RUN-LOG.md).
Live analysis: [`../live/LIVE_REVIEW_2026-12-30.md`](../live/LIVE_REVIEW_2026-12-30.md).
