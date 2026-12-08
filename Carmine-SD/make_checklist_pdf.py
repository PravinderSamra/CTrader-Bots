# -*- coding: utf-8 -*-
"""One-page daily pre-market checklist, drawn from the four modules."""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak)

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.path.join(HERE, "02-documentation", "Daily-Prep-Checklist.pdf")

INK, MUTE = colors.HexColor("#1b1b1b"), colors.HexColor("#6b6b6b")
BLUE, GREEN, RED = (colors.HexColor("#2d6cb3"), colors.HexColor("#2e8b57"),
                    colors.HexColor("#c0392b"))

S = {}
S["h1"]  = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15.5, leading=18,
                          textColor=INK, spaceAfter=1)
S["sub"] = ParagraphStyle("sub", fontName="Helvetica", fontSize=7.7, leading=10.0,
                          textColor=MUTE, spaceAfter=8)
S["band"]= ParagraphStyle("band", fontName="Helvetica-Bold", fontSize=7.9, leading=10,
                          textColor=colors.white, spaceBefore=0, spaceAfter=0)
S["h2"]  = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=10.0, leading=12.6,
                          textColor=INK, spaceBefore=4.5, spaceAfter=1.5)
S["item"]= ParagraphStyle("item", fontName="Helvetica", fontSize=8.3, leading=11.0,
                          textColor=INK, leftIndent=11, firstLineIndent=-11,
                          spaceAfter=1.5)
S["note"]= ParagraphStyle("note", fontName="Helvetica-Oblique", fontSize=8.0, leading=10.5,
                          textColor=MUTE, leftIndent=11, spaceAfter=2)
S["fill"]= ParagraphStyle("fill", fontName="Helvetica", fontSize=8.4, leading=12.6,
                          textColor=INK, leftIndent=11, spaceAfter=1)
S["nev"] = ParagraphStyle("nev", fontName="Helvetica", fontSize=8.2, leading=10.9,
                          textColor=INK, leftIndent=11, firstLineIndent=-11,
                          spaceAfter=1.5)

def P(t, s="item"): return Paragraph(t, S[s])
def box(t): return Paragraph("[&nbsp;&nbsp;]&nbsp; " + t, S["item"])
def band(t, col):
    tb = Table([[Paragraph(t, S["band"])]], colWidths=[174*mm], rowHeights=[5.8*mm])
    tb.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), col),
                            ("LEFTPADDING", (0,0), (-1,-1), 6),
                            ("VALIGN", (0,0), (-1,-1), "MIDDLE")]))
    return tb

F = []; A = F.append

A(P("Daily Prep", "h1"))
A(P("Carmine Rosato's method, with Elder Santis's volume-profile bias. In the order they "
    "run it, fifteen minutes before the open. If a step cannot be answered, that "
    "<i>is</i> the answer.", "sub"))

A(band("BEFORE THE OPEN", MUTE))
A(P("1 &#183; CONTEXT &#8212; what is the story today?", "h2"))
A(box("Daily and 4H: higher highs and higher lows, lower lows and lower highs, or flat?"))
A(box("<b>Balanced</b> (a range) or <b>imbalanced</b> (trending)? Balance means fade the "
      "extremes. Imbalance means trade continuation."))
A(box("How did zones behave <b>yesterday</b>? Did demand hold, or get cut through? "
      "<i>Same reaction, same result.</i>"))
A(box("Do related markets agree? For ES: the mega-cap names that drive it, NQ, and "
      "<b>VIX</b> - \"keep an eye on VIX... that's just going to support and fuel a "
      "further rally.\""))
A(box("Check <b>ForexFactory</b> for today's news - central-bank speakers, data "
      "releases, earnings. Mark the times on the chart."))
A(P("8:30am ET = 1:30pm UK, an hour before the open. 10:00am ET = 3:00pm UK, which lands "
    "<i>inside</i> your session, half an hour after it starts.", "note"))

A(P("1b &#183; VOLUME PROFILE &#8212; the mechanical bias", "h2"))
A(box("Last <b>2-3 RTH sessions</b>: are the value areas stacking <b>higher</b>, "
      "<b>overlapping</b>, or <b>lower</b>?"))
A(P("Premarket value vs <i>previous session</i> value area: &nbsp;<b>above</b> = long "
    "&nbsp;&#183;&nbsp; <b>inside</b> = rotational &nbsp;&#183;&nbsp; <b>below</b> = short", "fill"))
A(box("Still unclear? <b>First 30 minutes</b> - did we accept outside the previous value "
      "area, or come back inside it?"))
A(P("Bias &#8594; &nbsp;<b>long only</b>&nbsp; / &nbsp;<b>short only</b>&nbsp; / "
    "&nbsp;<b>rotational</b>", "fill"))
A(P("If the three disagree, that is the answer: rotational, and no trade unless a level "
    "is reached. Value tells you what candles cannot - a liquidity grab moves price but "
    "not value.", "note"))

A(P("2 &#183; LEVELS &#8212; where would I act?", "h2"))
A(box("Draw top-down: weekly, daily, 4H, 1H, 30m, 15m."))
A(box("Mark the <b>base</b> that came before the violent move, not the move itself."))
A(box("Delete any zone price has already gone through. It is not weakened, it is gone."))
A(box("Pick the <b>one key level</b> that matters today. Two numbers, a band - never a "
      "single price."))
A(box("<b>Filter:</b> a level only counts if a volume profile level and a zone sit in "
      "the same place. Use the <i>prior</i> session's profile, never the one still "
      "forming. Long bias &#8594; VAH then POC. Short bias &#8594; VAL then POC."))
A(box("Tag each one <b>HVN</b> (expect chop before any reaction) or <b>LVN</b> (expect a "
      "fast rejection). That decides which entry trigger to wait for."))
A(P("Two levels. One above, one below. Everything else comes off the chart.", "note"))

A(P("3 &#183; THE PLAN &#8212; write both sides, before the open", "h2"))
A(P("If it holds above &nbsp;<b>______________</b>&nbsp; &#8594; long, target "
    "&nbsp;<b>______________</b>", "fill"))
A(P("If it rejects and loses &nbsp;<b>______________</b>&nbsp; &#8594; short, target "
    "&nbsp;<b>______________</b>", "fill"))
A(box("At least <b>2:1</b> on each, measured from the entry I would <i>actually</i> get - "
      "not the ideal one."))
A(box("I am not predicting which one happens. I am writing both and letting price pick."))

A(PageBreak())
A(band("DURING THE SESSION", BLUE))
A(P("4 &#183; THE GATE &#8212; all three, or no trade", "h2"))
A(box("<b>CONTEXT</b> - does today's story support this side?"))
A(box("<b>LOCATION</b> - is price <i>at</i> my level, or just near it?"))
A(box("<b>CONFIRMATION</b> - is the side I want actually showing up?"))
A(box("Two steps, not one. <b>(1)</b> absorption, exhaustion or a trapped participant. "
      "<b>(2)</b> the other side takes control and trades <i>past</i> the wall. Step 1 "
      "alone is not an entry."))
A(box("<b>Targets:</b> whichever comes first - VWAP, a <b>naked</b> high or low (one "
      "price has not already traded through), or the opposing zone."))
A(box("If the nearest reversal level is less than <b>1:1</b> away, do not take profit "
      "there - move to break-even when price reaches it."))
A(P("Until you have real order-flow data: use acceptance vs rejection. Price turned away "
    "quickly = the level held. Price consolidating at the level = it is failing in slow "
    "motion, so switch to continuation.", "note"))

A(band("AFTER THE CLOSE", GREEN))
A(P("5 &#183; REVIEW &#8212; five minutes, every day", "h2"))
A(box("Did I follow the plan? (not: did I make money)"))
A(box("If I lost, was it the <b>analysis</b> or the <b>behaviour</b>?"))
A(box("Record the screen. Watch back what you would have done differently."))

A(band("THE NEVERS", RED))
A(Spacer(1, 3))
for t in [
    "Never trade the <b>middle</b> of a range.",
    "Never be the <b>first buyer or first seller</b>. Let the second test prove it.",
    "Never buy the breakout. Let it break, mark where the buyers showed up, buy the pullback.",
    "Never long above the high of day, or short below the low of day.",
    "<b>If I miss my planned entry, I do not create a trade in the opposite direction.</b> "
    "Wait for new development, or sit out.",
    "A missed move is not a loss. It is information about who is in control.",
    "Skipping the day is a valid outcome. \"Do I skip days because I don't see a setup? "
    "100%. 100%.\"",
    "Never enter on absorption alone, before the other side has been rewarded.",
    "Never wait for a candle to close before entering. Closes are for stop placement, "
    "not for entries - order flow does not care where a candle ends.",
    "A profitable trade at worse than 1:1 is still a <b>bad trade</b>. Judge by R, "
    "never by the money.",
]:
    A(Paragraph("&#8212;&nbsp; " + t, S["nev"]))

bad = set()
for f in F:
    if isinstance(f, Paragraph):
        for ch in f.text:
            try: ch.encode("cp1252")
            except UnicodeEncodeError: bad.add(ch)
if bad: raise SystemExit("non-WinAnsi: %r" % sorted(bad))

doc = SimpleDocTemplate(OUT, pagesize=A4, leftMargin=18*mm, rightMargin=18*mm,
                        topMargin=15*mm, bottomMargin=12*mm,
                        title="Daily Prep Checklist", author="Carmine-SD syllabus")
doc.build(F)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
