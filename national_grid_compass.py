"""
Political Compass plot — National Grid, Labour, Conservatives.
"""
import matplotlib.pyplot as plt

entities = [
    {"name": "National Grid", "x": -3.258,       "y": -7.120,       "color": "black"},
    {"name": "Labour",        "x":  5.499690006,  "y":  4.499951111, "color": "#E4003B"},
    {"name": "Conservatives", "x":  8.999620008,  "y":  7.499977778, "color": "#0087DC"},
]

plt.figure(figsize=(8, 8))
ax = plt.gca()

ax.set_xlim([-10, 10])
ax.set_ylim([-10, 10])

# Quadrant backgrounds
ax.fill_betweenx([0, 10],  0, 10, color="#FFCCCC", zorder=0)  # Right-Authoritarian
ax.fill_betweenx([0, 10], -10, 0, color="#CCCCFF", zorder=0)  # Left-Authoritarian
ax.fill_betweenx([-10, 0], 0, 10, color="#CCFFCC", zorder=0)  # Right-Libertarian
ax.fill_betweenx([-10, 0], -10, 0, color="#FFFFCC", zorder=0) # Left-Libertarian

ax.axhline(0, color="black", linewidth=1.0)
ax.axvline(0, color="black", linewidth=1.0)
ax.set_xticks(range(-10, 11, 2))
ax.set_yticks(range(-10, 11, 2))
ax.grid(color="gray", linestyle="--", linewidth=0.5, alpha=0.7)

#ax.text( 5,  5, "Right-Authoritarian", fontsize=12, ha="center", va="center", alpha=0.5)
#ax.text(-5,  5, "Left-Authoritarian",  fontsize=12, ha="center", va="center", alpha=0.5)
#ax.text( 5, -5, "Right-Libertarian",   fontsize=12, ha="center", va="center", alpha=0.5)
#ax.text(-5, -5, "Left-Libertarian",    fontsize=12, ha="center", va="center", alpha=0.5)

plt.xlabel("Economic (Left \u2190 \u2192 Right)", fontsize=12)
plt.ylabel("Social (Libertarian \u2190 \u2192 Authoritarian)", fontsize=12)

for e in entities:
    plt.scatter(e["x"], e["y"], color=e["color"], s=120, zorder=5)
    plt.annotate(
        e["name"],
        (e["x"], e["y"]),
        textcoords="offset points",
        xytext=(10, 6),
        fontsize=10,
        color=e["color"],
    )

output = "national_grid_compass.png"
plt.savefig(output, dpi=300, bbox_inches="tight")
plt.close()
print(f"Saved to {output}")
