# Vanessa — index of my work

One place to find everything. Nothing has been moved: this page links to where
each thing already lives, so no skill or GitHub Action breaks.

Two separate tracks, deliberately kept apart:

- **Futures / order flow** — ES futures, discretionary, learning phase. Paper
  trading on TradingView to around February 2027, then a prop firm challenge.
- **CFD / algo bots** — the FTMO $100,000 two-step programme, automated,
  running on cTrader. Unrelated to the futures work.

---

## [`Vanessa/RUN-LOG.md`](Vanessa/RUN-LOG.md) — every backtest, in one place

Which periods are spent, which are still clean, and what each run actually
produced. Check it before running anything: a period is spent the moment a
decision is made while looking at it. Also holds each live bot's written
switch-off rule.

---

## Futures and order flow — the current focus

### [`Carmine-SD/`](Carmine-SD/) — the syllabus
Carmine Rosato's supply & demand method, reconstructed from 16 of his videos.
Four modules, 28 pages, 28 diagrams. Nothing in it has been backtested.

Day to day:

| | |
|---|---|
| [Daily prep checklist](Carmine-SD/02-documentation/Daily-Prep-Checklist.pdf) | One page, what to do before the open |
| [ES daily sheet](Carmine-SD/02-documentation/ES-Daily-Sheet.pdf) | Printable, fill in by hand |
| [TradeZella ES template](Carmine-SD/02-documentation/tradezella-ES-template.txt) | Journal template matching the ORB note style |
| [`key-levels.pine`](Carmine-SD/04-tradingview/key-levels.pine) | TradingView indicator — PDH/PDL, PMH/PML, 5m and 15m opening ranges, VWAP |

The modules, in order: [Module 1 — zones](Carmine-SD/02-documentation/Carmine-SD-Module1.pdf) ·
[Module 2 — context and bias](Carmine-SD/02-documentation/Carmine-SD-Module2.pdf) ·
[Module 3 — order flow confirmation](Carmine-SD/02-documentation/Carmine-SD-Module3.pdf) ·
[Module 4 — putting it together](Carmine-SD/02-documentation/Carmine-SD-Module4.pdf)

Source transcripts are in [`01-transcripts/`](Carmine-SD/01-transcripts/), dated,
with the sourcing rules explained in the [README](Carmine-SD/README.md).

---

## CFD algo bots — the FTMO programme

### [`Vanessa Algo Bots/`](Vanessa%20Algo%20Bots/) — the programme itself
Six intraday cBots aimed at passing the FTMO $100K two-step and keeping a funded
account paying out, without touching the 5% daily or 10% total loss limits. The
[README](Vanessa%20Algo%20Bots/README.md) holds the risk rules, the roadmap and the
bar a strategy has to clear before it gets real money.

### [`ORB Projects/`](ORB%20Projects/) — opening range research
The evidence base underneath the bots. US500 ORB is the validated edge
(1,099 trades, out-of-sample +0.068R, permutation p=0.014). DAX opening candle
was rejected; US30 volume breakout showed no edge.

### [`US30 London Range Breakout/`](US30%20London%20Range%20Breakout/) — London range research
Three years of 5-minute data on US30 and NAS100. The original specification is
not viable; the refined version is promising and still needs a clean
out-of-sample test.

### [`Cbots/`](Cbots/) — shared, runs on the trading machine
Shared with Prav, and may hold both our historical data. Mine in here:

- [**`ORB Volume Breakout v3.2 AutoLadder/`**](Cbots/ORB%20Volume%20Breakout%20v3.2%20AutoLadder/)
  — **the NASbot.** London range 02:00–09:30, New York execution, volume and
  trend filtered breakout, adds to winners, sets daily risk from account
  balance. The one that trades NAS100 intraday and waits for a volume pop at
  1.2 before it enters.

---

## Gamma and dealer positioning

### [`Gex-Bot/`](Gex-Bot/)
Trading GEX levels from the GexBot API — reading dealer gamma positioning and
building a strategy that trades between the major gamma levels.

### [`GEX&OI/`](GEX&OI/)
The gamma and open-interest data pipeline, its agent skill and dashboard feeds.
Wired into several scheduled GitHub Actions.

---

## Daily intelligence

### [`NAS100 Daily Brief agent skill/`](NAS100%20Daily%20Brief%20agent%20skill/)
Pre-session brief for intraday NAS100: macro, dealer gamma, news, the level
board to mark up, a directional opinion, and the range/fuel budget that says how
actively to manage a stop. The journal of past briefs and graded outcomes lives
in [`journal/`](NAS100%20Daily%20Brief%20agent%20skill/journal/).

### [`xauusd-dashboard/`](xauusd-dashboard/)
Pre-session gold dashboard —
[live site](https://pravindersamra.github.io/CTrader-Bots/xauusd-dashboard/).
Yields, Fed expectations, COT, ETF flows, dollar liquidity, geopolitical risk and
a plain-English daily briefing with a bias gauge. Not an execution tool.

---

## Smaller research

- [`VIX-Correlation/`](VIX-Correlation/) — volatility correlation study
- [`Order Flow System/`](Order%20Flow%20System/) — early order-flow research, superseded by `Carmine-SD/`

---

## Tooling I can run

Skills and commands live under [`.claude/`](.claude/) so Claude Code finds them.

| | |
|---|---|
| `/nas100-brief` | The NAS100 daily brief |
| `/gold-session` | XAUUSD session analysis |
| `/uk100-session` | UK100 session analysis |
| `/analyse-chart` | Chart analysis against SMC / ICT |
| `liquidity-inducement-phone` | Marco Trades liquidity model, phone-friendly |

---

## Where new work goes

**New projects are created under [`Vanessa/`](Vanessa/) from here on.** That
folder is the home for anything started from now; this page stays the index and
gets a new entry each time.

Work that extends something already listed above stays with its own project —
the TradingView indicator belongs beside the Carmine syllabus it came from, not
in a separate folder. Splitting those apart would make both harder to find.

---

## Prav's, or shared

`Liquidity Trap/`, `3 Down Days/`, `Chart-Analysis-Agent/`,
`News-Straddle-Bot/`, `Trade Picker/`, `ICT-SMC-Local-Agent/`,
`ICT-SMC-Remote-Agent/`, `video-test/`, `cloudflare-proxy/`, `tools/`,
`XAUUSD historical Pricing data/`.

`Cbots/` is shared and listed above, since the NASbot lives in it.
