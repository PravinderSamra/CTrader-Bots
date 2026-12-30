# Live review — FTMO challenge, 30 September to 24 December 2026

Source: cTrader export `cT_7560910_2026-12-30_10-40.csv`, account 7560910.
77 closed trades. Balance **$96,825.98 → $92,975.89**, net **−$3,850.09**.

From the $100,000 start the account is down **$7,024**, so 70% of the $10,000
FTMO allowance is spent and **$2,975 of headroom remains**.

## Totals by bot

| Bot | Trades | Net | Win rate | Worst single trade |
|---|---|---|---|---|
| Daily mean reversion (DSY-A/D) | 20 | **−$2,978** | 60% | −$790 |
| NASbot (ORBV / ORBVL) | 40 | −$1,460 | 25% | −$830 |
| Pre-FOMC drift | 4 | +$173 | 75% | −$11 |
| Bollinger dip | 11 | +$421 | 73% | −$97 |
| unlabelled | 2 | −$6 | 50% | −$7 |

**Two of the four bots made money over the window.**

## The turn: 15 November

Peak balance was **$99,992.99 on 15 November** — seven dollars short of back to
even, after the NASbot's +$3,082 (5 Nov) and +$3,199 (13 Nov). Everything since
is the drawdown.

| | Before/on 15 Nov | After 15 Nov |
|---|---|---|
| NASbot | **+$3,486** | **−$4,946** |
| Mean reversion | −$613 | −$2,365 |
| Bollinger dip | +$205 | +$215 |
| Pre-FOMC drift | +$95 | +$78 |
| **Total** | **+$3,167** | **−$7,017** |

Two different answers depending on the question. Over the **whole window** the
mean reversion bot is the biggest loser. **Since the peak**, the NASbot has lost
more than twice what the mean reversion bot has. The mean reversion bot caused
the turn; the NASbot's losing streak has driven most of the fall since.

## Finding 1 — the mean reversion bot's basket is correlated with itself

Four disaster stops inside two days:

| Date | Market | Label | Net |
|---|---|---|---|
| 19 Nov | US30 | DSY-D | −$651.23 |
| 20 Nov | GER40 | DSY-D | −$688.37 |
| 20 Nov | US500 | DSY-D | −$705.49 |
| 20 Nov | GER40 | DSY-A | −$599.70 |

With two small Bollinger losses the same day, **−$2,780 over two sessions.**

The research established this bot has almost no correlation with the NASbot
(−0.01), and that held. But correlation was measured *between bots*, never
*within* this one. It holds up to five index positions at once — US30, GER40,
US500, UK100, US100 — which fall together. A market that drops for several days
running takes every position at the same time.

**Every one of those stops performed to specification.** The strategy one-pager
(`Cbots/Daily Systems/Daily-Systems-strategy-and-backtest.pdf`) sets the
emergency stop at 3× the average daily range of the last 20 days, roughly 4–6%
below entry, and predicts an emergency stop costs **−$500 to −$800** at $13,000
notional. The six live ones came in at −$586, −$790, −$651, −$688, −$705 and
−$600. Nothing malfunctioned.

The same holds at day level. The backtest's worst day was **−$2,009**, hit by
the $2,000 daily guard. The mean reversion bot's worst live day, 20 November,
was **−$1,993** — just under the guard, and within $16 of the worst day the
backtest ever produced.

So the gap is not magnitude, which was modelled correctly and is capped daily.
It is **consecutive days**. The daily guard stops one bad session; nothing stops
the next one. 19 and 20 November were −$651 and −$1,993 back to back, and the
size cap could not help: it allows total open positions up to 1.5× the balance,
about eleven positions at $13,000 each, so with five open it was never close to
binding. The cap limits size, not sameness.

**Not a rule breach.** The written rule is back to demo below a 62% win rate
over the last 50 trades, or drawdown past ~7%.

- **Win rate:** DSY-D alone is **56% over 16 trades** against 73% backtested —
  about 1.5 standard errors, and well short of the 50-trade sample the rule
  specifies.
- **Drawdown:** the ~7% is account-level. The one-pager quotes the backtest's
  worst drawdown as 5.25% of a $100,000 account, so 7% was set just above it:
  about **$7,000**. DSY-D is down **$2,954, roughly 3%** — not breached, and not
  close.

Watch, do not act.

## Finding 2 — the NASbot is inside its historical range

Nine-day losing streak against a backtest maximum of **11**. 20% winning days
live against 36% backtested, which on 25 days is about 1.7 standard errors — not
significant.

Its whole profit is two days. Strip 5 and 13 November and the remaining 23
trading days are −$7,741. That is the documented design: a 36% win rate carried
by rare large winners, and it has not had one since 13 November.

Position sizes have fallen from 6.66 to 4.16 lots, so the risk ladder is
de-risking on its own as the balance drops. No intervention needed.

Separately, a cold-start analysis of the Size 5 full-window log: taking every
possible start date and measuring how far below the opening balance the account
ever fell, the median start date reaches −5.2R, 21% reach −10R, 4.6% reach
−17.6R, and the worst ever observed is −27R. The current drawdown, if the whole
of it were attributed to this bot, sits near the 5th percentile. It is not.

## Finding 3 — the two small bots are working

Bollinger dip +$421 on 11 trades at 73%, pre-FOMC drift +$173 on 4 trades.
Both match their backtested behaviour. Neither is big enough to offset the
other two, which is a sizing observation rather than a fault.

## What this says

Nothing here has breached a written rule. The NASbot is in a deep but
historically normal streak and is managing its own risk down. The mean reversion
bot has found a weakness that the stress testing did not model, and is the one
to watch against its 50-trade rule.

The open question is whether the mean reversion bot should cap how many
correlated index positions it holds at once. That is a change to a live bot and
should be tested before it is made, not decided during a drawdown.
