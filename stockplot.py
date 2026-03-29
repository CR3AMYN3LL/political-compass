import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
from datetime import datetime
import numpy as np

# ── Data ──────────────────────────────────────────────────────────────────────
raw = """01.05.2024	8.822
02.05.2024	8.855
03.05.2024	8.980
07.05.2024	9.160
08.05.2024	9.210
09.05.2024	9.302
10.05.2024	9.340
13.05.2024	9.315
14.05.2024	9.361
15.05.2024	9.503
16.05.2024	9.553
17.05.2024	9.499
20.05.2024	9.453
21.05.2024	9.428
22.05.2024	9.428
23.05.2024	8.404
24.05.2024	8.015
28.05.2024	7.899
29.05.2024	7.555
30.05.2024	7.597
31.05.2024	7.952
03.06.2024	7.984
04.06.2024	8.217
05.06.2024	8.125
06.06.2024	8.139
07.06.2024	8.188
10.06.2024	8.218
11.06.2024	8.128
12.06.2024	8.267
13.06.2024	8.222
14.06.2024	8.309
17.06.2024	8.250
18.06.2024	8.423
19.06.2024	8.488
20.06.2024	8.525
21.06.2024	8.467
24.06.2024	8.373
25.06.2024	8.431
26.06.2024	8.361
27.06.2024	8.284
28.06.2024	8.314
01.07.2024	8.341
02.07.2024	8.412
03.07.2024	8.593
04.07.2024	8.691
05.07.2024	8.742"""

dates, prices = [], []
for line in raw.strip().split("\n"):
    d, p = line.split("\t")
    dates.append(datetime.strptime(d.strip(), "%d.%m.%Y"))
    prices.append(float(p.strip()) * 100)   # convert £ → GBp

# ── Key dates ─────────────────────────────────────────────────────────────────
election_call  = datetime(2024, 5, 22)
election_day   = datetime(2024, 7, 4)
price_at_call  = prices[dates.index(election_call)]
price_at_drop  = prices[dates.index(datetime(2024, 5, 29))]
price_election = prices[dates.index(election_day)]

# ── Style ─────────────────────────────────────────────────────────────────────
plt.rcParams.update({
    "font.family":         "serif",
    "font.serif":          ["Computer Modern Roman", "DejaVu Serif", "Times New Roman"],
    "font.size":           11,
    "axes.linewidth":      0.8,
    "xtick.direction":     "in",
    "ytick.direction":     "in",
    "xtick.major.size":    4,
    "ytick.major.size":    4,
    "xtick.minor.size":    2,
    "ytick.minor.size":    2,
    "xtick.minor.visible": True,
    "ytick.minor.visible": True,
    "axes.grid":           True,
    "grid.color":          "#cccccc",
    "grid.linewidth":      0.4,
    "grid.linestyle":      "--",
    "figure.dpi":          150,
})

fig, ax = plt.subplots(figsize=(7, 4))
fig.patch.set_facecolor("white")
ax.set_facecolor("white")

# ── Shaded regions ────────────────────────────────────────────────────────────
# Pre-announcement period
ax.axvspan(dates[0], election_call,
           alpha=0.06, color="#4169E1", zorder=0)
# Post-announcement / campaign period
ax.axvspan(election_call, election_day,
           alpha=0.06, color="#ef4444", zorder=0)
# Post-election
ax.axvspan(election_day, dates[-1],
           alpha=0.06, color="#10b981", zorder=0)

# ── Price line ────────────────────────────────────────────────────────────────
ax.plot(dates, prices, color="#1a3a5c", linewidth=1.8, zorder=4)

# ── Vertical event lines ──────────────────────────────────────────────────────
ax.axvline(election_call, color="#333333", linewidth=1.0,
           linestyle="--", zorder=3)
ax.axvline(election_day,  color="#333333", linewidth=1.0,
           linestyle="--", zorder=3)

# ── Annotations ───────────────────────────────────────────────────────────────
ax.annotate("Election called\n22 May 2024\n$S_0 = 942.80$ GBp",
            xy=(election_call, price_at_call),
            xytext=(datetime(2024, 5, 10), 810),
            fontsize=8.5, color="#333333", ha="center",
            arrowprops=dict(arrowstyle="->", color="#666666", lw=0.8))

ax.annotate("Election day\n4 Jul 2024",
            xy=(election_day, price_election),
            xytext=(datetime(2024, 6, 19), 810),
            fontsize=8.5, color="#333333", ha="center",
            arrowprops=dict(arrowstyle="->", color="#666666", lw=0.8))

# Drop annotation
ax.annotate("$-$20.0\\% in one week",
            xy=(datetime(2024, 5, 29), price_at_drop),
            xytext=(datetime(2024, 6, 4), 740),
            fontsize=8.5, color="#c0392b", ha="left",
            arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.8))

# Model signal dot
ax.scatter([election_call], [price_at_call],
           color="#c0392b", s=40, zorder=5)

# ── Region labels ─────────────────────────────────────────────────────────────
ax.text(datetime(2024, 5, 10), 965, "Pre-announcement",
        fontsize=8, color="#4169E1", ha="center", alpha=0.8)
ax.text(datetime(2024, 6, 12), 965, "Campaign period",
        fontsize=8, color="#c0392b", ha="center", alpha=0.8)
ax.text(datetime(2024, 7, 4) + (dates[-1] - datetime(2024, 7, 4)) / 2,
        965, "Post-election",
        fontsize=8, color="#10b981", ha="center", alpha=0.8)

# ── Axes formatting ───────────────────────────────────────────────────────────
ax.set_xlabel("Date", fontsize=11)
ax.set_ylabel("Price (GBp)", fontsize=11)
ax.set_xlim(dates[0], dates[-1])
ax.set_ylim(700, 990)
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
ax.xaxis.set_minor_locator(mdates.WeekdayLocator())
ax.yaxis.set_major_locator(plt.MultipleLocator(50))
ax.yaxis.set_minor_locator(plt.MultipleLocator(10))

#ax.set_title(
#    "Figure 3: National Grid plc Closing Price, 1 May -- 5 July 2024\n"
#    r"Prices in GBp (Great British pence); source: Bloomberg HP",
#    fontsize=10, pad=10)

plt.tight_layout()
plt.savefig("ng_price.pdf", bbox_inches="tight", dpi=300)
plt.savefig("ng_price.png", bbox_inches="tight", dpi=300)
print("Saved.")