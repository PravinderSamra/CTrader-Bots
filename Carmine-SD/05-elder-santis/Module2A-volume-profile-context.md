# Module 2A — Volume profile context (Elder Santis)

An addendum to Module 2, not a replacement for it.

**Sources:** four YouTube transcripts, December 2026 — the full-system
overview, the order-flow deep dive, a one-to-one coaching call with a
student, and a week-of-trades review. Quotes marked **HIS WORDS** are verbatim. Nothing here has been
backtested.

---

## Why this is an addendum and not a second system

His framework is the same as Carmine's, step for step:

> **HIS WORDS:** *"my system has three total steps right it has the context
> of the market has the location of the trades and it has confirmation"*

That is CLC. The confirmation layer is the same vocabulary too — aggressive
and passive, absorption, exhaustion, trapped participants, control, Bookmap
heatmap plus footprint, delta.

**What differs is the context layer**, and that is worth taking, because it
answers mechanically a question Carmine only answers by feel.

| | Carmine | Elder |
|---|---|---|
| Context | Trend from candlesticks: higher highs and lows | **Value area migration on the volume profile** |
| Daily bias | Discretionary — "one level" he draws | **Premarket value vs previous session value** |
| Location | Supply and demand zones | **Zones that coincide with volume profile levels** |
| What to expect at a level | Not specified | **HVN = chop, LVN = fast rejection** |
| Confirmation | Absorption / exhaustion / trapped, then entry | Same, but **two explicit steps** |
| Targets | High of day, low of day | **Naked highs and lows, VWAP** |

---

## 0. What a volume profile actually is

Ordinary volume bars show **volume by time** — how much traded in each
five-minute slot. A volume profile turns that on its side and shows
**volume by price** — how much traded *at each price*, regardless of when.

> **HIS WORDS:** *"imagine you shift the normal volume bars sideways. So now
> you have volume by price and you can see exactly at what price point had
> the most and least amount of volume at any and every given session."*

Drawn for one trading session it gives a horizontal histogram, widest where
the most business was done. Three readings come off it:

| | What it is |
|---|---|
| **POC** — point of control | The single price with the most volume. The session's centre of gravity. |
| **Value area** | The band containing **70% of the session's volume**. Where buyers and sellers agreed price was fair. |
| **VAH / VAL** | The top and bottom edges of that band. |

> **HIS WORDS:** *"inside that box is the basic value area. This is where the
> 70% of the transactions occur that day… the value area high is the top of
> that level and value area low is the bottom."*

Each session gives you one box. **The sequence of boxes is the context
signal** — that is the whole of section 1 below.

### Two more readings, within the profile

| | What it is | What to expect |
|---|---|---|
| **HVN** — high volume node | A price where a lot traded | **Chop.** Price slows and rotates. A good place to take profit. |
| **LVN** — low volume node | A price where little traded | **Speed.** Price rejects fast or passes straight through. |

> **HIS WORDS:** *"to build a high volume node, you need a lot of
> transactions, a lot of trades. And what that usually means is
> consolidation… A low volume node is the opposite. Very little business was
> done here. You're going to expect quick rejection."*

### Which profile, and where to find it

He uses the **RTH session profile** — 09:30 to 16:00 New York, one box per
regular session. Not the 24-hour profile, because the overnight is thin and
would distort the value area.

You already have this: the **`SVP HD`** indicator on your Bookmap chart is
session volume profile. On TradingView it is the *Session Volume Profile*
indicator, available on paid tiers.

**You need two profiles side by side:** yesterday's completed session, and
the overnight/premarket one currently forming. Comparing those two is the
bias rule.

---

## 1. The bias rule

Six weeks ago the open question was how to decide bullish or bearish when
timeframes contradict each other. This is a rule rather than a judgement.

### 1a. Value migration, last 2–3 sessions

Each session's RTH volume profile gives a box: value area high, point of
control, value area low. Read the sequence of boxes, not the candles.

| Boxes are | Bias |
|---|---|
| Stacking **higher** | Bullish |
| **Overlapping** each other | Balanced — expect rotation |
| Stacking **lower** | Bearish |

> **HIS WORDS:** *"the market's never going to be moving straight up making
> perfect higher highs and higher lows… so the volume profile is letting me
> find out when we're having these dips before we continue to push up or
> maybe when we're just grabbing liquidity."*

The point: a liquidity grab moves the candles but not the value. The profile
tells them apart.

### 1b. Premarket value vs previous session value — the core rule

| Premarket value is building | Bias |
|---|---|
| **Above** the previous session's value area | Long |
| **Inside** it | Balanced, rotational |
| **Below** it | Short |

> **HIS WORDS:** *"value areas building above I'm long, if it's building
> below I'm short, and if it's building inside I'm thinking we're going to
> be in a balanced range."*

### 1c. First 30 minutes — the tiebreak

If 1a and 1b disagree, or neither is clear, watch whether the first 30
minutes of RTH **accepts** outside the previous value area or returns inside
it.

- Opened above, holds above after 30 minutes → bullish confirmed
- Opened above, sells back inside and builds volume there → expect rotation
  back toward the value area low
- Opened below and accepts below → bearish, strongly

### Decision table for the daily sheet

```
Value migration (2-3 sessions):   higher / overlapping / lower
Premarket vs previous value:      above / inside / below
First 30 min:                     accepted out / returned inside / unclear
---------------------------------------------------------------
BIAS:                             long only / short only / rotational
```

If the three disagree, that is itself the answer: **rotational, and the
day is a stand-aside unless a level is reached.**

---

## 2. Location — two levels a day, not twenty

The coaching call opens with a trader who had fifty levels on screen and no
idea which mattered.

> **HIS WORDS:** *"there's crazy stack levels, you're going to not care
> about them. You're going to be like, okay, value area high, PC. Is there
> supply and demand here? Cool. There is. I'm going to focus on these levels
> only."*

**The filter: a level only counts if a volume profile level and a supply or
demand zone sit in the same place.** Everything else comes off the chart.

Which volume profile levels depends on the bias:

| Bias | Watch | For |
|---|---|---|
| Long | Previous session **value area high** and **POC** | Longs on a retest |
| Short | Previous session **value area low** and **POC** | Shorts on a retest |

Two levels. One above, one below. That is the day's chart.

**Use the PRIOR session's profile, not the one currently forming.**

> **HIS WORDS:** *"the prior session volume profile level is not the current
> session."*

The day's own profile is still being built and its levels move all session.
Yesterday's are fixed.

### The bias has an invalidation level

| Bias | Entries | Thesis dies at |
|---|---|---|
| Long | Previous **VAH**, then **POC** as the last line | Previous **VAL** |
| Short | Previous **VAL**, then **POC** as the last line | Previous **VAH** |

> **HIS WORDS:** *"the previous value area high is going to be support. The
> previous PC will be the last line of support and if we reach the value
> area low, it's going to invalidate my long bias."*

> **HIS WORDS:** *"A level is a location of interest, not an entry trigger."*

### High and low volume nodes — what to expect when you get there

| Node | Means | Expect |
|---|---|---|
| **High volume node** | Lots of business done here | **Chop first**, then maybe a reaction. Good place to take profit. |
| **Low volume node** | Little business done | **Fast rejection** or fast passage. Price moves through quickly. |

> **HIS WORDS:** *"This will help me determine what kind of entry trigger I
> should be looking for and what kind of entry trigger I should be using."*

This is genuinely new information. It tells you the **character** of the
reaction before price arrives, not merely that there may be one.

---

## 3. Confirmation — the fight, the flip and the push

He names the three phases: **the fight** (price reaches the level and both
sides contest it), **the flip** (one side is absorbed or exhausted), and
**the push** (the other side takes control). You enter on the push.

> **HIS WORDS:** *"one side gets aggressive and dies out or gets absorbed
> and the other side takes control. Our entry triggers on that third step."*

**Step 1 — a reversal sign.** One of:

- **Absorption** — large aggressive volume repeatedly hitting a wall and
  price not moving. Spread across a candle or several.
- **Exhaustion** — each push weaker than the last; delta shrinking as price
  continues in that direction.
- **Trapped participant** — absorption located at the extreme of the candle.

> **HIS WORDS:** *"trap players are going to be absorption but not all
> absorption are trap participants… if it's at the very very top of the
> candle, or if it's kind of all the way in between."*

That is a sharper definition than Carmine gives: **a trap is absorption at
the candle's extreme**, which is why it reads as a failed push rather than
a struggle.

**Step 2 — control.** The other side fills the wall *and* trades past it.

> **HIS WORDS:** *"there's just a wall that was standing in the way and it
> just got blasted right through. Now going that direction is much easier
> because there's no more wall."*

**Step 1 alone is not an entry.** It says a reversal is possible. Step 2
says it is happening.

> **HIS WORDS:** *"entering on absorption before the other side gets
> rewarded is a massive mistake. A lot of people will come into a zone,
> right? You start to see buyers get absorbed, buyers get absorbed, buyers
> get absorbed, and they just automatically enter here. You do not want to
> do that."*

### VWAP is a gate as well as a target

Before taking a short, he wants price to be **under VWAP** — or to watch the
sellers push it under — rather than entering while VWAP is still below as
support.

> **HIS WORDS:** *"since VWAP here is in the way, I'm going to look for the
> market to have aggressive sellers underneath VWAP to be able to take this
> trade."*

### The quality check

> **HIS WORDS:** *"my best trades usually go with me right instantly. And if
> it doesn't, it kind of negates how confident I am."*

If a step-2 entry does not move your way almost immediately, the read was
weaker than it looked.

### Track the two separately

> **HIS WORDS:** *"track them differently in tags… these are trades I took
> that just had exhaustion and absorption, and these are trades I took that
> had exhaustion absorption plus the other side coming in and being
> aggressive… you will see the difference in win rate is pretty
> significant."*

Two tags: **`step 1 only`** and **`step 1 + control`**. After thirty trades
the data says whether waiting for control is worth the worse entry price.

---

## 4. Targets — naked highs and lows

The most mechanical rule in the three videos, and the direct answer to
"where should my take profit go".

> **HIS WORDS:** *"if these highs get broken and invalid, I stop focusing on
> them… I want to just pay attention to the naked lower highs and the naked
> higher highs. This level for me once it got broken into a new high, it's
> not going to be as important."*

**Naked** = a high or low that price has not yet traded through. Once it has
been taken out, it is spent and stops being a target.

> **HIS WORDS:** *"I used to look at that too, but the data showed me that
> the naked ones are just much more reliable."*

### The hierarchy

Take profit at **whichever comes first** between entry and the next
opposing zone:

1. **VWAP**
2. A **naked** high or low
3. An opposing supply or demand zone

If none of those is within reach, use a fixed point target and trail to it
rather than inventing a level.

### The partial rule, precisely

At the **first level price could reverse from**:

| That level is | Do |
|---|---|
| **At least 1:1** away | Take a partial **and** move to break-even |
| **Less than 1:1** away | Move to break-even **only** — take the partial at the first 1:1 instead |

> **HIS WORDS:** *"I only take partial if it's at least a one. If we have a
> level that we could reverse like a low coming up and it's not a one…
> I'll then just go break even… I'll then take partial the first one to
> one."*

> **HIS WORDS:** *"I love a free play. I love a free setup. I'll take a free
> trade any given day of the week."*

Never bank a partial at a worse-than-1:1 price. Either the trade pays
properly or it costs nothing.

---

## 5. He manages a prop account differently from his own

Worth knowing before the Apex challenge, because it cuts against the high-R
approach in Carmine's material.

> **HIS WORDS:** *"Prop accounts is very different. I take what I can get on
> prop accounts. I just go for one to one mostly, no runners, nothing else.
> I just do break even and trail a lot."*

On his live account he lets winners run and leaves runners on a VIX spike.
On a prop account with a drawdown he banks 1:1 and trails.

**That is a real tension, not a detail.** A 1:1 target needs better than a
50% win rate to pay, where 4:1 needs only 20%. He is trading a different
objective on a prop account — survive the drawdown and reach payout — not
maximising expectancy.

Which is right for you is a decision for when you have your own win rate.
Flagging it so the choice is conscious.

## 6. Judge a trade by its R, not its P&L

> **HIS WORDS:** *"A dollar number alone tells you absolutely nothing. What
> matters is the size and risk next to every result."*

He counts a trade that made money at worse than 1:1 as a **bad trade**:

> **HIS WORDS:** *"I risked $9,000 to make $2,000. Now tell me how that
> makes sense. Is this a good trade even though we made money? No… I still
> classify those as kind of a loss."*

This is the same point as logging R rather than currency, pushed one step
further: **a profitable trade with a bad R is a process failure**, and the
journal should record it as one.

## 7. Two habits he tells the student to drop

**Waiting for a candle to close before entering.**

> **HIS WORDS:** *"when you're not looking at order flow, candle closing and
> times are irrelevant… order flow doesn't care whether a candle closes or
> not. Orders come into the market at any given time."*

Candle closes are for **stop placement** — a mechanical invalidation you can
backtest — not for entries.

**Running several order-flow tools at once.**

> **HIS WORDS:** *"let's not use fifty different orderflow platforms at the
> start. Let's just get you familiar and really good with one of them."*

---

## 8. What to change on the daily sheet

Add above the existing fields:

```
--- VOLUME PROFILE CONTEXT ---
Value migration (last 2-3 sessions): higher / overlapping / lower
Premarket value vs previous value:   above / inside / below
First 30 min acceptance:             out / back inside / unclear
Bias:                                long only / short only / rotational

--- THE TWO LEVELS ---
Level above:  ________  (VP level + zone)   HVN / LVN
Level below:  ________  (VP level + zone)   HVN / LVN

--- TARGETS ---
Nearest naked high:  ________
Nearest naked low:   ________
VWAP at open:        ________
```

And two new tags: `step 1 only`, `step 1 + control`.

---

## 9. Caveats

**The marketing.** Both system videos open with payout screenshots and close
with a funnel to a course or a one-to-one programme. The method stands or
falls on its own; the $172,000 is not evidence of anything.

**Not backtested.** As with the Carmine material, none of this has been
tested on data. It is a description of what he says he does.

**His numbers are his.** He has watched ES and SPY every open for over a
decade. The read speed he demonstrates is not a starting point.

> **HIS WORDS:** *"reading this fight took me a very very long time to get
> right. The best way you'll do it with yourself is going to be just by
> experience."*
