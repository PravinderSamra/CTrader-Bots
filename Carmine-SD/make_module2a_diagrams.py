# -*- coding: utf-8 -*-
"""Schematic diagrams for Module 2A: volume profile context, after Elder Santis.

Every diagram illustrates something stated in the four transcripts under
05-elder-santis/transcripts. Nothing here is invented technique.
"""
import numpy as np
from sdplot import (plt, Rectangle, OUT, DEMAND, SUPPLY, INK, MUTE,
                    candle, finish, save)

BLUE = "#2d6cb3"
VAL_FILL = "#2d6cb3"
GOLD = "#b8860b"

print("module 2A diagrams")


def profile(ax, x0, width, lows, vols, color=BLUE, alpha=0.30, lw=0.0):
    """Horizontal volume-by-price histogram anchored at x0, growing left."""
    h = lows[1] - lows[0]
    mx = max(vols)
    for y, v in zip(lows, vols):
        w = width * v / mx
        ax.add_patch(Rectangle((x0 - w, y), w, h * 0.86,
                               facecolor=color, alpha=alpha, edgecolor=color,
                               lw=lw, zorder=2))


# ---------------- 1. what a volume profile is ----------------
fig, ax = plt.subplots(figsize=(10.4, 5.4))
ys = np.arange(3.0, 7.0, 0.25)
# fat in the middle, thin at the extremes
vols = np.exp(-((ys - 5.0) ** 2) / 0.95) + 0.06
profile(ax, 4.3, 3.9, ys, vols)

C = [(5.0,4.3,4.6,4.75,4.2),(5.8,4.6,5.1,5.2,4.5),(6.6,5.1,4.85,5.25,4.7),
     (7.4,4.85,5.25,5.35,4.8),(8.2,5.25,5.0,5.4,4.95),(9.0,5.0,5.35,5.5,4.9),
     (9.8,5.35,5.15,5.45,5.05),(10.6,5.15,4.95,5.3,4.6),(11.4,4.95,5.2,5.3,4.9)]
for c in C: candle(ax, *c)

ax.plot([0.3, 11.9], [5.0, 5.0], color=GOLD, lw=2.0, zorder=6)
ax.add_patch(Rectangle((0.3, 4.1), 11.7, 1.8, facecolor=VAL_FILL, alpha=0.08,
                       edgecolor=VAL_FILL, lw=1.0, ls=(0, (4, 3)), zorder=1))
for yv, lab in [(5.90, "VALUE AREA HIGH"), (4.10, "VALUE AREA LOW")]:
    ax.plot([0.3, 11.9], [yv, yv], color=VAL_FILL, lw=1.2, zorder=5)
    ax.text(12.2, yv, lab, fontsize=8.4, color=VAL_FILL, fontweight="bold",
            ha="left", va="center")
ax.text(12.2, 5.0, "POINT OF CONTROL", fontsize=8.4, color=GOLD,
        fontweight="bold", ha="left", va="center")
ax.text(12.2, 5.0 - 0.30, "most volume traded here", fontsize=7.8, color=MUTE,
        ha="left", va="center")
ax.text(0.45, 3.35, "volume by PRICE", fontsize=8.6, color=BLUE,
        fontweight="bold", ha="left")
ax.text(0.45, 3.12, "(the profile, turned on its side)", fontsize=7.8,
        color=MUTE, ha="left")
ax.text(0.45, 2.90, "wider bar = more volume traded at that price", fontsize=7.8,
        color=MUTE, ha="left")
ax.text(8.2, 3.35, "the value area holds 70% of the session's volume",
        fontsize=8.4, color=VAL_FILL, ha="center", fontweight="bold")
ax.set_xlim(0, 16.6); ax.set_ylim(2.75, 6.95)
finish(ax, "What a volume profile is",
       "Ordinary volume bars show volume by time. A profile shows volume by price.")
save(fig, "e-01-what-a-profile-is.png")


# ---------------- 2. value migration over 2-3 sessions ----------------
fig, axs = plt.subplots(1, 3, figsize=(11.6, 4.3))
cases = [("Stacking HIGHER", [3.4, 4.3, 5.2], DEMAND, "BULLISH"),
         ("OVERLAPPING", [4.1, 4.3, 4.2], GOLD, "BALANCED  -  expect rotation"),
         ("Stacking LOWER", [5.2, 4.3, 3.4], SUPPLY, "BEARISH")]
for ax, (title, centres, col, verdict) in zip(axs, cases):
    for i, cy in enumerate(centres):
        x0 = 1.2 + i * 2.6
        ax.add_patch(Rectangle((x0, cy - 0.85), 1.9, 1.7, facecolor=col,
                               alpha=0.16, edgecolor=col, lw=1.2, zorder=2))
        ax.plot([x0, x0 + 1.9], [cy, cy], color=col, lw=1.8, zorder=3)
        ax.text(x0 + 0.95, cy - 1.05, ["2 ago", "yesterday", "today"][i],
                fontsize=7.6, color=MUTE, ha="center", va="top")
    ax.text(4.6, 7.25, title, fontsize=9.6, color=INK, fontweight="bold",
            ha="center")
    ax.text(4.6, 1.45, verdict, fontsize=9.0, color=col, fontweight="bold",
            ha="center")
    ax.set_xlim(0.2, 9.0); ax.set_ylim(1.0, 7.7)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
fig.suptitle("Value migration  -  read the last 2 to 3 sessions",
             fontsize=11.5, fontweight="bold", color=INK, x=0.055, ha="left", y=1.02)
fig.text(0.055, 0.965, "Each box is one RTH session's value area. The line inside is its point of control.",
         fontsize=8.5, color=MUTE, ha="left")
save(fig, "e-02-value-migration.png")


# ---------------- 3. premarket value vs previous session value ----------------
fig, axs = plt.subplots(1, 3, figsize=(11.6, 4.6))
cases = [("ABOVE", 6.25, DEMAND, "LONG bias"),
         ("INSIDE", 4.30, GOLD, "ROTATIONAL"),
         ("BELOW", 2.35, SUPPLY, "SHORT bias")]
for ax, (where, pmy, col, verdict) in zip(axs, cases):
    ax.add_patch(Rectangle((0.9, 3.25), 2.6, 2.1, facecolor=MUTE, alpha=0.16,
                           edgecolor=MUTE, lw=1.2, zorder=2))
    ax.text(2.2, 5.52, "YESTERDAY", fontsize=7.8, color=MUTE,
            fontweight="bold", ha="center", va="bottom")
    ax.text(3.62, 5.35, "VAH", fontsize=7.4, color=MUTE, ha="left", va="center")
    ax.text(3.62, 3.25, "VAL", fontsize=7.4, color=MUTE, ha="left", va="center")
    ax.add_patch(Rectangle((5.1, pmy - 0.72), 2.3, 1.44, facecolor=col,
                           alpha=0.22, edgecolor=col, lw=1.4, zorder=3))
    ax.text(6.25, pmy + 0.95, "PREMARKET", fontsize=7.8, color=col,
            fontweight="bold", ha="center", va="bottom")
    ax.text(4.3, 7.55, where, fontsize=10.2, color=col, fontweight="bold",
            ha="center")
    ax.text(4.3, 0.75, verdict, fontsize=9.4, color=col, fontweight="bold",
            ha="center")
    ax.set_xlim(0.3, 8.4); ax.set_ylim(0.3, 8.1)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
fig.suptitle("The bias rule  -  premarket value against yesterday's value area",
             fontsize=11.5, fontweight="bold", color=INK, x=0.045, ha="left", y=1.02)
fig.text(0.045, 0.962, "\"value areas building above I'm long, building below I'm short, building inside"
                       "  -  a balanced range\"",
         fontsize=8.5, color=MUTE, ha="left", style="italic")
save(fig, "e-03-premarket-bias.png")


# ---------------- 4. high and low volume nodes ----------------
fig, ax = plt.subplots(figsize=(10.4, 5.2))
ys = np.arange(2.6, 7.2, 0.22)
vols = (np.exp(-((ys - 4.0) ** 2) / 0.18) * 1.0      # HVN
        + np.exp(-((ys - 6.3) ** 2) / 0.55) * 0.55
        + np.exp(-((ys - 3.0) ** 2) / 0.40) * 0.45
        + 0.05)
vols[np.abs(ys - 5.35) < 0.30] = 0.07                # LVN
profile(ax, 4.0, 3.4, ys, vols)

ax.plot([0.3, 11.6], [4.0, 4.0], color=SUPPLY, lw=1.8, zorder=5)
ax.text(11.95, 4.0, "HIGH volume node", fontsize=9.0, color=SUPPLY,
        fontweight="bold", ha="left", va="center")
ax.text(11.95, 3.72, "lots of business done here", fontsize=7.9, color=MUTE,
        ha="left", va="center")
ax.text(11.95, 3.50, "expect CHOP before any reaction", fontsize=7.9,
        color=SUPPLY, ha="left", va="center")

ax.plot([0.3, 11.6], [5.35, 5.35], color=DEMAND, lw=1.8, zorder=5)
ax.text(11.95, 5.35, "LOW volume node", fontsize=9.0, color=DEMAND,
        fontweight="bold", ha="left", va="center")
ax.text(11.95, 5.07, "almost nothing traded here", fontsize=7.9, color=MUTE,
        ha="left", va="center")
ax.text(11.95, 4.85, "expect a FAST rejection, or fast passage", fontsize=7.9,
        color=DEMAND, ha="left", va="center")

# chop at the HVN
cx = [5.0, 5.6, 6.2, 6.8, 7.4, 8.0]
cy = [4.05, 3.92, 4.08, 3.95, 4.06, 3.98]
for i, (x, y) in enumerate(zip(cx, cy)):
    candle(ax, x, y, cy[min(i + 1, len(cy) - 1)], y + 0.14, y - 0.14, w=0.26)
ax.text(6.5, 3.45, "price rotates", fontsize=8.0, color=SUPPLY, ha="center")
# fast move through the LVN
ax.annotate("", xy=(9.6, 6.15), xytext=(9.6, 4.70),
            arrowprops=dict(arrowstyle="-|>", color=DEMAND, lw=2.2))
ax.text(9.95, 5.90, "straight through", fontsize=8.0, color=DEMAND,
        ha="left", va="center")
ax.set_xlim(0.2, 17.6); ax.set_ylim(2.4, 7.3)
finish(ax, "High and low volume nodes  -  what to expect before price gets there",
       "\"this will help me determine what kind of entry trigger I should be looking for\"")
save(fig, "e-04-hvn-lvn.png")


# ---------------- 5. the two-level filter ----------------
fig, ax = plt.subplots(figsize=(10.4, 5.4))
ys = np.arange(2.4, 7.4, 0.22)
# the profile's own peaks sit exactly where the two kept levels are
vols = (np.exp(-((ys - 5.95) ** 2) / 0.16) * 0.90
        + np.exp(-((ys - 3.15) ** 2) / 0.20) * 1.00
        + np.exp(-((ys - 4.60) ** 2) / 1.40) * 0.30 + 0.05)
profile(ax, 3.1, 2.6, ys, vols)

clutter = [6.62, 6.30, 5.40, 5.05, 4.25, 3.80, 2.75, 2.52]
for y in clutter:
    ax.add_patch(Rectangle((3.4, y - 0.07), 8.0, 0.14, facecolor=MUTE,
                           alpha=0.13, edgecolor="none", zorder=2))
    ax.text(11.62, y, "x", fontsize=8.6, color=MUTE, ha="center", va="center",
            fontweight="bold")
ax.text(7.4, 7.08, "every other zone comes off the chart", fontsize=8.4,
        color=MUTE, ha="center", style="italic")

for y, col, lab, note in [(5.95, SUPPLY, "LEVEL ABOVE", "profile VAH  +  supply zone"),
                          (3.15, DEMAND, "LEVEL BELOW", "profile POC  +  demand zone")]:
    ax.add_patch(Rectangle((3.4, y - 0.26), 8.0, 0.52, facecolor=col, alpha=0.26,
                           edgecolor=col, lw=1.6, zorder=4))
    ax.plot([3.1, 3.4], [y, y], color=col, lw=1.6, zorder=5)
    ax.text(12.1, y + 0.12, lab, fontsize=9.2, color=col, fontweight="bold",
            ha="left", va="center")
    ax.text(12.1, y - 0.20, note, fontsize=8.0, color=MUTE, ha="left", va="center")
ax.text(0.35, 7.08, "the profile", fontsize=8.4, color=BLUE, fontweight="bold",
        ha="left")
ax.text(0.35, 2.28, "the two widest parts of the profile are the two levels",
        fontsize=7.9, color=MUTE, ha="left")
ax.set_xlim(0.2, 17.4); ax.set_ylim(2.12, 7.35)
finish(ax, "Two levels a day  -  the filter",
       "A level only counts where a volume profile level and a supply or demand zone sit together.")
save(fig, "e-05-two-levels.png")


# ---------------- 6. the fight, the flip, the push ----------------
fig, ax = plt.subplots(figsize=(10.8, 5.4))
ax.add_patch(Rectangle((0.4, 5.70), 12.6, 0.50, facecolor=SUPPLY, alpha=0.18,
                       edgecolor=SUPPLY, lw=1.4, zorder=1))
ax.text(0.55, 6.32, "YOUR LEVEL", fontsize=8.6, color=SUPPLY,
        fontweight="bold", ha="left", va="bottom")

C = [(1.5,4.6,5.1,5.2,4.5),(2.3,5.1,5.6,5.7,5.0),(3.1,5.6,5.88,5.98,5.5)]
for c in C: candle(ax, *c)
for x, o, c_, h, l in [(4.1,5.88,5.92,6.02,5.80),(4.9,5.92,5.86,6.00,5.78),
                       (5.7,5.86,5.90,6.01,5.79),(6.5,5.90,5.84,5.99,5.76)]:
    candle(ax, x, o, c_, h, l)
for x, o, c_, h, l in [(7.5,5.84,5.70,5.90,5.62),(8.3,5.70,5.40,5.76,5.30),
                       (9.1,5.40,4.95,5.46,4.85),(9.9,4.95,4.55,5.02,4.45),
                       (10.7,4.55,4.20,4.62,4.10)]:
    candle(ax, x, o, c_, h, l)

phases = [(1.5, 3.4, "1  THE FIGHT", MUTE,
           "price reaches the level,\nboth sides contest it"),
          (4.1, 6.5, "2  THE FLIP", GOLD,
           "buyers absorbed or exhausted\nbig effort, price will not move"),
          (7.5, 10.7, "3  THE PUSH", DEMAND,
           "sellers take control and trade\nPAST the wall  -  ENTER HERE")]
for x0, x1, lab, col, note in phases:
    ax.plot([x0 - 0.42, x1 + 0.42], [3.55, 3.55], color=col, lw=2.2, zorder=4)
    ax.plot([x0 - 0.42, x0 - 0.42], [3.45, 3.65], color=col, lw=2.2)
    ax.plot([x1 + 0.42, x1 + 0.42], [3.45, 3.65], color=col, lw=2.2)
    ax.text((x0 + x1) / 2, 3.35, lab, fontsize=9.2, color=col,
            fontweight="bold", ha="center", va="top")
    ax.text((x0 + x1) / 2, 2.98, note, fontsize=7.9, color=MUTE, ha="center",
            va="top", linespacing=1.45)

ax.scatter([4.5, 5.3, 6.1], [6.05, 6.06, 6.04], s=[260, 190, 120],
           color=DEMAND, alpha=0.55, zorder=6)
ax.text(5.3, 6.55, "big aggressive buying, no reward", fontsize=8.0,
        color=DEMAND, ha="center")
ax.scatter([8.74, 9.54], [5.62, 5.18], s=[330, 400], color=SUPPLY, alpha=0.75,
           edgecolor="white", linewidth=1.2, zorder=7)
ax.text(10.1, 5.62, "big aggressive selling", fontsize=8.0, color=SUPPLY,
        ha="left", va="center")
ax.text(10.1, 5.38, "that DOES move price", fontsize=8.0, color=SUPPLY,
        ha="left", va="center")
ax.annotate("", xy=(11.5, 4.15), xytext=(10.9, 4.15),
            arrowprops=dict(arrowstyle="-|>", color=DEMAND, lw=2.4))
ax.text(11.7, 4.15, "ENTRY", fontsize=9.4, color=DEMAND, fontweight="bold",
        ha="left", va="center")
ax.set_xlim(0.2, 15.4); ax.set_ylim(2.1, 6.95)
finish(ax, "The fight, the flip and the push",
       "Step 1 alone is not an entry. It says a reversal is possible; step 2 says it is happening.")
save(fig, "e-06-fight-flip-push.png")


# ---------------- 7. naked highs and lows ----------------
fig, ax = plt.subplots(figsize=(10.8, 5.2))
path_x = np.array([0.6,1.4,2.2,3.0,3.8,4.6,5.4,6.2,7.0,7.8,8.6,9.4,10.2,11.0,11.8])
path_y = np.array([3.4,4.3,3.9,5.1,4.4,5.9,5.2,6.4,5.6,6.1,5.0,5.5,4.3,4.8,3.6])
for i in range(len(path_x) - 1):
    o, c_ = path_y[i], path_y[i + 1]
    candle(ax, path_x[i], o, c_, max(o, c_) + 0.16, min(o, c_) - 0.16, w=0.30)

# broken - price has already traded through them
for y in [4.3, 5.1, 5.9]:
    ax.plot([0.4, 12.4], [y, y], color=MUTE, lw=1.0, ls=(0, (4, 3)), zorder=3)
    ax.text(12.6, y, "broken  -  spent", fontsize=7.9, color=MUTE, ha="left",
            va="center")
# naked - not yet traded through
for y, col, lab in [(6.4, SUPPLY, "NAKED HIGH"), (3.4, DEMAND, "NAKED LOW")]:
    ax.plot([0.4, 12.4], [y, y], color=col, lw=2.0, zorder=5)
    ax.text(12.6, y + 0.12, lab, fontsize=9.0, color=col, fontweight="bold",
            ha="left", va="center")
    ax.text(12.6, y - 0.18, "a real target", fontsize=7.9, color=col,
            ha="left", va="center")
ax.text(0.55, 2.72, "\"the data showed me that the naked ones are just much more reliable\"",
        fontsize=8.4, color=MUTE, ha="left", style="italic")
ax.set_xlim(0.2, 17.2); ax.set_ylim(2.5, 6.95)
finish(ax, "Naked highs and lows  -  where the take profit goes",
       "Once price has traded through a level it is spent. Only the untouched ones count.")
save(fig, "e-07-naked-levels.png")

print("done")
