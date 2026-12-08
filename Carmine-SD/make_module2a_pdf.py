# -*- coding: utf-8 -*-
"""Module 2A reference PDF: volume profile context, after Elder Santis.

An addendum to Module 2. Sources: four transcripts in 05-elder-santis/
transcripts. HIS WORDS is a direct quote, lightly punctuated, since the
source is auto-generated captions. ReportLab's built-in fonts are WinAnsi,
so the build asserts every character is cp1252-encodable.
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image,
                                Table, TableStyle, KeepTogether)

HERE = os.path.dirname(os.path.abspath(__file__))
DIA  = os.path.join(HERE, "03-diagrams")
OUT  = os.path.join(HERE, "02-documentation", "Carmine-SD-Module2A-Elder.pdf")

INK, MUTE = colors.HexColor("#1b1b1b"), colors.HexColor("#6b6b6b")
BLUE = colors.HexColor("#2d6cb3")
RULE = colors.HexColor("#d4d4d4")
HEAD = colors.HexColor("#f0f2f5")

S = {}
S["h1"]   = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=20, leading=24,
                           textColor=INK, spaceAfter=2)
S["sub"]  = ParagraphStyle("sub", fontName="Helvetica", fontSize=10, leading=14,
                           textColor=MUTE, spaceAfter=14)
S["h2"]   = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=13, leading=16,
                           textColor=INK, spaceBefore=14, spaceAfter=5)
S["h3"]   = ParagraphStyle("h3", fontName="Helvetica-Bold", fontSize=10.4, leading=14,
                           textColor=INK, spaceBefore=9, spaceAfter=3)
S["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.6, leading=14,
                           textColor=INK, spaceAfter=6)
S["quote"]= ParagraphStyle("quote", fontName="Helvetica-Oblique", fontSize=9.4,
                           leading=13.5, textColor=colors.HexColor("#333333"),
                           leftIndent=10, spaceBefore=3, spaceAfter=7)
S["gap"]  = ParagraphStyle("gap", fontName="Helvetica", fontSize=9.3, leading=13,
                           textColor=colors.HexColor("#8a5a00"), spaceAfter=6)
S["key"]  = ParagraphStyle("key", fontName="Helvetica-Bold", fontSize=10.4,
                           leading=15, textColor=BLUE, spaceBefore=4, spaceAfter=8)
S["tc"]   = ParagraphStyle("tc", fontName="Helvetica", fontSize=9.0, leading=12,
                           textColor=INK)
S["th"]   = ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=9.0, leading=12,
                           textColor=INK)
S["cap"]  = ParagraphStyle("cap", fontName="Helvetica", fontSize=8.3, leading=11,
                           textColor=MUTE, spaceBefore=3, spaceAfter=11)
S["mono"] = ParagraphStyle("mono", fontName="Courier", fontSize=8.6, leading=12.4,
                           textColor=INK, leftIndent=8, spaceAfter=6)

def P(t, s="body"): return Paragraph(t, S[s])

def img(name, w=168*mm):
    from PIL import Image as PILImage
    path = os.path.join(DIA, name)
    iw, ih = PILImage.open(path).size
    return Image(path, width=w, height=w*ih/iw)

def fig(name, caption, w=168*mm):
    return KeepTogether([Spacer(1, 4), img(name, w), P(caption, "cap")])

def tbl(rows, widths):
    data = [[Paragraph(c, S["th"] if i == 0 else S["tc"]) for c in r]
            for i, r in enumerate(rows)]
    t = Table(data, colWidths=[w*mm for w in widths], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), HEAD),
        ("LINEBELOW",  (0, 0), (-1, 0), 0.6, RULE),
        ("LINEBELOW",  (0, 1), (-1, -2), 0.3, RULE),
        ("VALIGN",     (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING",(0, 0), (-1, -1), 5),
        ("RIGHTPADDING",(0,0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING",(0,0), (-1, -1), 4),
    ]))
    return t

F = []
A = F.append

A(P("Supply &amp; Demand - Module 2A", "h1"))
A(P("Volume profile context, after Elder Santis. An addendum to Module 2.<br/>"
    "Built from four of his videos. Compiled 8 December 2026.", "sub"))

A(P("How to read this", "h2"))
A(P("<b>HIS WORDS</b> is a direct quote, lightly punctuated - the source is "
    "auto-generated captions. The four transcripts are in "
    "<i>05-elder-santis/transcripts</i> so any quote can be checked in context."))
A(P("<b>NOTHING HERE HAS BEEN BACKTESTED.</b> It is a description of what he says he "
    "does, the same standing as the Carmine material. Both of his system videos open "
    "with payout screenshots and close with a funnel to a course. Weigh the method, not "
    "the numbers.", "gap"))

A(P("Why this is an addendum, not a second system", "h2"))
A(P("\"<b>my system has three total steps right it has the context of the market has the "
    "location of the trades and it has confirmation</b>\"", "quote"))
A(P("That is CLC - the same framework, step for step. The confirmation layer is the same "
    "vocabulary too: aggressive and passive, absorption, exhaustion, trapped "
    "participants, control, Bookmap heatmap plus footprint, delta."))
A(P("What differs is the context layer, and it is worth taking, because it answers "
    "mechanically a question Carmine only answers by feel."))
A(tbl([["", "Carmine", "Elder"],
       ["Context", "Trend from candlesticks", "Value area migration"],
       ["Daily bias", "Discretionary", "Premarket value vs previous value"],
       ["Location", "Supply and demand zones", "Zones that coincide with profile levels"],
       ["At a level", "Not specified", "HVN = chop, LVN = fast rejection"],
       ["Confirmation", "Absorption, then entry", "Same, but two explicit steps"],
       ["Targets", "High of day, low of day", "Naked highs and lows, VWAP"]],
      [26, 62, 80]))

A(P("0. What a volume profile actually is", "h2"))
A(P("Ordinary volume bars show <b>volume by time</b> - how much traded in each "
    "five-minute slot. A volume profile turns that on its side and shows <b>volume by "
    "price</b> - how much traded at each price, regardless of when."))
A(P("\"imagine you shift the normal volume bars sideways. So now you have volume by price "
    "and you can see exactly at what price point had the most and least amount of volume "
    "at any and every given session.\"", "quote"))
A(fig("e-01-what-a-profile-is.png",
      "The same session twice. On the right, candles - volume by time. On the left, the "
      "profile - volume by price. The value area is the band holding 70% of it."))
A(P("Drawn for one session it gives a horizontal histogram, widest where the most "
    "business was done. Three readings come off it:"))
A(tbl([["", "What it is"],
       ["POC - point of control", "The single price with the most volume. The session's centre of gravity."],
       ["Value area", "The band containing <b>70% of the session's volume</b>. Where buyers and sellers agreed price was fair."],
       ["VAH / VAL", "The top and bottom edges of that band."]],
      [38, 130]))
A(Spacer(1, 7))
A(P("Each session gives one box. <b>The sequence of boxes is the context signal</b>, "
    "which is all of section 1."))

A(P("Two more readings, within the profile", "h3"))
A(tbl([["", "What it is", "What to expect"],
       ["HVN", "A price where a lot traded", "<b>Chop.</b> Price slows and rotates. A good place to take profit."],
       ["LVN", "A price where little traded", "<b>Speed.</b> Price rejects fast or passes straight through."]],
      [14, 58, 96]))
A(Spacer(1, 7))
A(fig("e-04-hvn-lvn.png",
      "The same level behaves differently depending on how much business was done there. "
      "This is known before price arrives, and it decides which trigger to wait for."))
A(P("\"to build a high volume node, you need a lot of transactions... And what that "
    "usually means is consolidation... A low volume node is the opposite. Very little "
    "business was done here. You're going to expect quick rejection.\"", "quote"))

A(P("Which profile, and where to find it", "h3"))
A(P("He uses the <b>RTH session profile</b> - 09:30 to 16:00 New York, one box per "
    "regular session. Not the 24-hour profile, because the overnight is thin and would "
    "distort the value area."))
A(P("You already have this: the <b>SVP HD</b> indicator on your Bookmap chart is session "
    "volume profile. On TradingView it is the Session Volume Profile indicator, on paid "
    "tiers. You need <b>two</b> side by side: yesterday's completed session, and the "
    "overnight one currently forming. Comparing those two is the bias rule."))

A(P("1. The bias rule", "h2"))
A(P("This is the part worth having. It answers mechanically the question left open six "
    "weeks ago: how to decide bullish or bearish when timeframes contradict each other."))

A(P("1a. Value migration, last 2-3 sessions", "h3"))
A(P("Read the sequence of boxes, not the candles."))
A(tbl([["Boxes are", "Bias"],
       ["Stacking <b>higher</b>", "Bullish"],
       ["<b>Overlapping</b> each other", "Balanced - expect rotation"],
       ["Stacking <b>lower</b>", "Bearish"]],
      [55, 113]))
A(Spacer(1, 7))
A(fig("e-02-value-migration.png",
      "Each box is one RTH session's value area, the line inside it the point of control. "
      "Read the sequence, not the candles."))
A(P("\"the market's never going to be moving straight up making perfect higher highs and "
    "higher lows... so the volume profile is letting me find out when we're having these "
    "dips before we continue to push up or maybe when we're just grabbing liquidity.\"",
    "quote"))
A(P("The point: a liquidity grab moves the candles but not the value. The profile tells "
    "them apart."))

A(P("1b. Premarket value vs previous session value - the core rule", "h3"))
A(tbl([["Premarket value is building", "Bias"],
       ["<b>Above</b> the previous session's value area", "Long"],
       ["<b>Inside</b> it", "Balanced, rotational"],
       ["<b>Below</b> it", "Short"]],
      [85, 83]))
A(Spacer(1, 7))
A(fig("e-03-premarket-bias.png",
      "Yesterday's value area in grey, the overnight profile beside it. Where the second "
      "sits against the first is the bias."))
A(P("\"<b>value areas building above I'm long, if it's building below I'm short, and if "
    "it's building inside I'm thinking we're going to be in a balanced range.</b>\"",
    "quote"))

A(P("1c. First 30 minutes - the tiebreak", "h3"))
A(P("If 1a and 1b disagree, or neither is clear, watch whether the first 30 minutes of "
    "RTH <b>accepts</b> outside the previous value area or returns inside it."))
A(P("&#8226;&nbsp; Opened above, holds above after 30 minutes &#8594; bullish confirmed<br/>"
    "&#8226;&nbsp; Opened above, sells back inside and builds volume there &#8594; expect "
    "rotation back toward the value area low<br/>"
    "&#8226;&nbsp; Opened below and accepts below &#8594; bearish, strongly"))

A(P("The decision block for the daily sheet", "h3"))
A(P("Value migration (2-3 sessions):&nbsp; higher / overlapping / lower<br/>"
    "Premarket vs previous value:&nbsp;&nbsp;&nbsp;&nbsp; above / inside / below<br/>"
    "First 30 min:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
    "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; accepted out / back inside / unclear<br/>"
    "BIAS:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;"
    "&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; "
    "long only / short only / rotational", "mono"))
A(P("<b>If the three disagree, that is itself the answer: rotational, and the day is a "
    "stand-aside unless a level is reached.</b>", "key"))

A(P("2. Location - two levels a day, not twenty", "h2"))
A(P("The coaching call opens with a trader who had fifty levels on screen and no idea "
    "which mattered."))
A(P("\"there's crazy stack levels, you're going to not care about them. You're going to "
    "be like, okay, value area high, PC. Is there supply and demand here? Cool. There is. "
    "<b>I'm going to focus on these levels only.</b>\"", "quote"))
A(fig("e-05-two-levels.png",
      "Most zones fail the filter and come off the chart. What survives is where the "
      "profile is widest AND a zone already exists."))
A(P("<b>The filter: a level only counts if a volume profile level and a supply or demand "
    "zone sit in the same place.</b> Everything else comes off the chart."))
A(tbl([["Bias", "Watch", "For"],
       ["Long", "Previous <b>VAH</b>, then <b>POC</b>", "Longs on a retest"],
       ["Short", "Previous <b>VAL</b>, then <b>POC</b>", "Shorts on a retest"]],
      [20, 76, 72]))
A(Spacer(1, 7))
A(P("Two levels. One above, one below. That is the day's chart."))

A(P("Use the prior session's profile, not the one forming", "h3"))
A(P("\"the prior session volume profile level is <b>not</b> the current session.\"", "quote"))
A(P("The day's own profile is still being built and its levels move all session. "
    "Yesterday's are fixed."))

A(P("The bias has an invalidation level", "h3"))
A(tbl([["Bias", "Entries", "Thesis dies at"],
       ["Long", "Previous VAH, then POC as the last line", "Previous VAL"],
       ["Short", "Previous VAL, then POC as the last line", "Previous VAH"]],
      [20, 92, 56]))
A(Spacer(1, 7))
A(P("\"the previous value area high is going to be support. The previous PC will be the "
    "last line of support and if we reach the value area low, it's going to invalidate my "
    "long bias.\"", "quote"))
A(P("\"<b>A level is a location of interest, not an entry trigger.</b>\"", "quote"))

A(P("3. Confirmation - the fight, the flip and the push", "h2"))
A(P("He names the three phases: <b>the fight</b> (price reaches the level and both sides "
    "contest it), <b>the flip</b> (one side is absorbed or exhausted), and <b>the push</b> "
    "(the other side takes control). You enter on the push."))
A(fig("e-06-fight-flip-push.png",
      "Green bubbles are aggressive buying, red aggressive selling. In the flip the buying "
      "is large and price does not move. In the push the selling is large and it does."))
A(P("\"one side gets aggressive and dies out or gets absorbed and the other side takes "
    "control. <b>Our entry triggers on that third step.</b>\"", "quote"))

A(P("Step 1 - a reversal sign", "h3"))
A(P("<b>Absorption</b> - large aggressive volume repeatedly hitting a wall and price not "
    "moving. Spread across a candle or several.<br/>"
    "<b>Exhaustion</b> - each push weaker than the last; delta shrinking as price "
    "continues in that direction.<br/>"
    "<b>Trapped participant</b> - absorption located at the extreme of the candle."))
A(P("\"trap players are going to be absorption but not all absorption are trap "
    "participants... if it's at the very very top of the candle, or if it's kind of all "
    "the way in between.\"", "quote"))
A(P("That is a sharper definition than Carmine gives: <b>a trap is absorption at the "
    "candle's extreme</b>, which is why it reads as a failed push rather than a struggle."))

A(P("Step 2 - control", "h3"))
A(P("The other side fills the wall <i>and</i> trades past it."))
A(P("\"there's just a wall that was standing in the way and it just got blasted right "
    "through. Now going that direction is much easier because there's no more wall.\"",
    "quote"))
A(P("<b>Step 1 alone is not an entry.</b> It says a reversal is possible. Step 2 says it "
    "is happening.", "key"))
A(P("\"<b>entering on absorption before the other side gets rewarded is a massive "
    "mistake.</b> A lot of people will come into a zone, right? You start to see buyers "
    "get absorbed, buyers get absorbed, buyers get absorbed, and they just automatically "
    "enter here. You do not want to do that.\"", "quote"))

A(P("VWAP is a gate as well as a target", "h3"))
A(P("Before taking a short he wants price <b>under VWAP</b> - or watches the sellers push "
    "it under - rather than entering while VWAP is still below as support."))
A(P("\"since VWOP here is in the way, I'm going to look for the market to have aggressive "
    "sellers underneath VWOP to be able to take this trade.\"", "quote"))

A(P("The quality check", "h3"))
A(P("\"my best trades usually go with me right instantly. And if it doesn't, it kind of "
    "negates how confident I am.\"", "quote"))
A(P("If a step-2 entry does not move your way almost immediately, the read was weaker "
    "than it looked."))

A(P("Track the two separately", "h3"))
A(P("\"track them differently in tags... these are trades I took that just had exhaustion "
    "and absorption, and these are trades I took that had exhaustion absorption plus the "
    "other side coming in and being aggressive... <b>you will see the difference in win "
    "rate is pretty significant.</b>\"", "quote"))
A(P("Two tags: <b>step 1 only</b> and <b>step 1 + control</b>. After thirty trades the "
    "data says whether waiting for control is worth the worse entry price."))

A(P("4. Targets - naked highs and lows", "h2"))
A(P("The most mechanical rule in the four videos, and the direct answer to where a take "
    "profit should go."))
A(P("\"if these highs get broken and invalid, I stop focusing on them... I want to just "
    "pay attention to the <b>naked</b> lower highs and the naked higher highs. This level "
    "for me once it got broken into a new high, it's not going to be as important.\"",
    "quote"))
A(fig("e-07-naked-levels.png",
      "The dashed levels have already been traded through - spent, and no longer targets. "
      "Only the two solid ones have never been touched."))
A(P("<b>Naked</b> means a high or low that price has not yet traded through. Once it has "
    "been taken out, it is spent and stops being a target."))
A(P("\"I used to look at that too, but <b>the data showed me that the naked ones are just "
    "much more reliable.</b>\"", "quote"))

A(P("The hierarchy", "h3"))
A(P("Take profit at whichever comes first between entry and the next opposing zone: "
    "<b>1.</b> VWAP &nbsp; <b>2.</b> a naked high or low &nbsp; <b>3.</b> an opposing "
    "supply or demand zone. If none is within reach, use a fixed point target and trail "
    "to it rather than inventing a level."))

A(P("The partial rule, precisely", "h3"))
A(P("At the first level price could reverse from:"))
A(tbl([["That level is", "Do"],
       ["At least <b>1:1</b> away", "Take a partial <b>and</b> move to break-even"],
       ["<b>Less than 1:1</b> away", "Move to break-even <b>only</b> - take the partial at the first 1:1 instead"]],
      [40, 128]))
A(Spacer(1, 7))
A(P("\"I only take partial if it's at least a one. If we have a level that we could "
    "reverse like a low coming up and it's not a one... I'll then just go break even... "
    "I'll then take partial the first one to one.\"", "quote"))
A(P("\"I love a free play. I love a free setup. I'll take a free trade any given day of "
    "the week.\"", "quote"))
A(P("Never bank a partial at a worse-than-1:1 price. Either the trade pays properly or it "
    "costs nothing."))

A(P("5. He manages a prop account differently from his own", "h2"))
A(P("\"<b>Prop accounts is very different.</b> I take what I can get on prop accounts. I "
    "just go for one to one mostly, no runners, nothing else. I just do break even and "
    "trail a lot.\"", "quote"))
A(P("On his live account he lets winners run and leaves runners on a VIX spike. On a prop "
    "account with a drawdown he banks 1:1 and trails."))
A(P("<b>That is a real tension, not a detail.</b> A 1:1 target needs better than a 50% "
    "win rate to pay, where 4:1 needs only 20%. He is trading a different objective on a "
    "prop account - survive the drawdown and reach payout - not maximising expectancy. "
    "Which is right for you is a decision for when you have your own win rate.", "gap"))

A(P("6. Judge a trade by its R, not its P&amp;L", "h2"))
A(P("\"<b>A dollar number alone tells you absolutely nothing. What matters is the size and "
    "risk next to every result.</b>\"", "quote"))
A(P("He counts a trade that made money at worse than 1:1 as a bad trade:"))
A(P("\"I risked $9,000 to make $2,000. Now tell me how that makes sense. Is this a good "
    "trade even though we made money? No... I still classify those as kind of a loss.\"",
    "quote"))
A(P("The same point as logging R rather than currency, pushed one step further: <b>a "
    "profitable trade with a bad R is a process failure</b>, and the journal should record "
    "it as one."))

A(P("7. Two habits he tells the student to drop", "h2"))
A(P("<b>Waiting for a candle to close before entering.</b>"))
A(P("\"when you're not looking at order flow, candle closing and times are irrelevant... "
    "order flow doesn't care whether a candle closes or not. Orders come into the market "
    "at any given time.\"", "quote"))
A(P("Candle closes are for <b>stop placement</b> - a mechanical invalidation you can "
    "backtest - not for entries."))
A(P("<b>Running several order-flow tools at once.</b>"))
A(P("\"let's not use fifty different orderflow platforms at the start. Let's just get you "
    "familiar and really good with one of them.\"", "quote"))

A(P("8. What changed on the daily sheet", "h2"))
A(P("Already applied to <i>ES-Daily-Sheet.pdf</i> and <i>Daily-Prep-Checklist.pdf</i>:"))
A(P("&#8226;&nbsp; Value migration, premarket vs previous value, first-30-min acceptance "
    "and a written bias<br/>"
    "&#8226;&nbsp; Two levels, each tagged VAH / POC / VAL and HVN / LVN<br/>"
    "&#8226;&nbsp; Nearest naked high, nearest naked low and VWAP as target fields<br/>"
    "&#8226;&nbsp; New deviations: traded counter-trend, entered on step 1 only, no exit "
    "plan, stop change not confirmed<br/>"
    "&#8226;&nbsp; New tags for the journal: <b>step 1 only</b> and <b>step 1 + control</b>"))

A(P("9. Caveats", "h2"))
A(P("<b>The marketing.</b> Both system videos open with payout screenshots and close with "
    "a funnel. The method stands or falls on its own."))
A(P("<b>Not backtested.</b> As with the Carmine material, none of this has been tested on "
    "data. It is a description of what he says he does."))
A(P("<b>His numbers are his.</b> He has watched ES and SPY every open for over a decade. "
    "The read speed he demonstrates is not a starting point."))
A(P("\"reading this fight took me a very very long time to get right. The best way you'll "
    "do it with yourself is going to be just by experience.\"", "quote"))

bad = set()
for f in F:
    if isinstance(f, Paragraph):
        for ch in f.text:
            try: ch.encode("cp1252")
            except UnicodeEncodeError: bad.add(ch)
    elif isinstance(f, Table):
        for row in f._cellvalues:
            for cell in row:
                if isinstance(cell, Paragraph):
                    for ch in cell.text:
                        try: ch.encode("cp1252")
                        except UnicodeEncodeError: bad.add(ch)
if bad:
    raise SystemExit("non-WinAnsi characters present: %r" % sorted(bad))

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTE)
    canvas.drawString(21*mm, 10*mm, "Supply & Demand - Module 2A: Volume Profile Context")
    canvas.drawRightString(A4[0]-21*mm, 10*mm, "page %d" % doc.page)
    canvas.restoreState()

doc = SimpleDocTemplate(OUT, pagesize=A4,
                        leftMargin=21*mm, rightMargin=21*mm,
                        topMargin=18*mm, bottomMargin=16*mm,
                        title="Supply & Demand - Module 2A: Volume Profile Context",
                        author="Carmine-SD syllabus")
doc.build(F, onFirstPage=footer, onLaterPages=footer)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
