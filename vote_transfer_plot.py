"""
Illustrative plot of vote transfer in a two-round French-style election.

Round 1: four parties compete.
         Party 2 falls below the qualifying threshold and is eliminated.
Round 2: three parties remain; Party 2's votes are redistributed
         proportionally according to ideological proximity.

The stacked segments coloured with Party 2's colour in Round 2 show
exactly how many votes each surviving party received from the transfer.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# ── Colours ───────────────────────────────────────────────────────────────────
C1 = "#1a1a5e"   # Party 1 (dark navy)
C2 = "#2166ac"   # Party 2 (blue, eliminated)
C3 = "#e8a000"   # Party 3 (amber)
C4 = "#c0392b"   # Party 4 (red)

# ── Election data (all values in %, rounded to sum to 100) ───────────────────
#  Round 1
r1 = {"P1": 33, "P2": 12, "P3": 30, "P4": 25}   # sums to 100

#  Transfers from Party 2 to surviving parties (must sum to 12)
transfer = {"P1": 1, "P3": 8, "P4": 3}            # sums to 12

#  Round 2 base votes (identical to round-1 for surviving parties)
r2_own     = {"P1": r1["P1"], "P3": r1["P3"], "P4": r1["P4"]}
r2_from_p2 = {"P1": transfer["P1"], "P3": transfer["P3"], "P4": transfer["P4"]}
r2_total   = {k: r2_own[k] + r2_from_p2[k] for k in r2_own}
# P1→34, P3→38, P4→28  (sums to 100; winner flips from P1→P3)

# ── Shared layout constants ───────────────────────────────────────────────────
THRESHOLD = 12.5  # qualifying threshold (%)
BAR_W     = 0.55  # identical in both subplots
YLIM      = 46
FONTANN   = 11

# x positions: keep same coordinate system in both subplots so bar widths match.
# P1=0, P2=1, P3=2, P4=3.  Round 2 simply has no bar at position 1.
X_ALL = [0, 1, 2, 3]
X_R2  = [0, 2, 3]        # P1, P3, P4

vals_r1   = [r1["P1"], r1["P2"], r1["P3"], r1["P4"]]
colors_r1 = [C1, C2, C3, C4]

own_r2   = [r2_own["P1"],     r2_own["P3"],     r2_own["P4"]]
trans_r2 = [r2_from_p2["P1"], r2_from_p2["P3"], r2_from_p2["P4"]]
total_r2 = [r2_total["P1"],   r2_total["P3"],   r2_total["P4"]]
colors_r2 = [C1, C3, C4]

XLIM = (-0.5, 3.5)
TICK_LABELS = ["Party 1", "Party 2", "Party 3", "Party 4"]

# ── Figure: two rows, one column ──────────────────────────────────────────────
fig, (ax1, ax2) = plt.subplots(
    2, 1,
    figsize=(9, 11),
    sharex=True,
    gridspec_kw={"hspace": 0.12},
)

# ── Round 1 ───────────────────────────────────────────────────────────────────
bars1 = ax1.bar(
    X_ALL, vals_r1,
    color=colors_r1, width=BAR_W,
    edgecolor="white", linewidth=1.2,
    zorder=3,
)

ax1.axhline(
    y=THRESHOLD, color="#555555", linestyle="--", linewidth=1.4,
    label=f"Qualifying threshold ({THRESHOLD:.0f}%)",
    zorder=4,
)
ax1.fill_between(
    [XLIM[0], XLIM[1]], 0, THRESHOLD,
    color="#aaaaaa", alpha=0.08, zorder=0,
)

for bar, val in zip(bars1, vals_r1):
    ax1.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.6,
        f"{val}%",
        ha="center", va="bottom",
        fontweight="bold", fontsize=FONTANN,
    )


ax1.set_title("Round 1", fontsize=14, fontweight="bold", pad=8)
ax1.set_ylabel("Vote share (%)", fontsize=11)
ax1.set_ylim(0, YLIM)
ax1.set_xlim(*XLIM)
ax1.legend(fontsize=9, loc="upper right")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.yaxis.grid(True, linestyle=":", linewidth=0.7, color="#cccccc", zorder=0)
ax1.set_axisbelow(True)

# ── Round 2 ───────────────────────────────────────────────────────────────────
bars2_own = ax2.bar(
    X_R2, own_r2,
    color=colors_r2, width=BAR_W,
    edgecolor="white", linewidth=1.2,
    zorder=3,
)
bars2_trans = ax2.bar(
    X_R2, trans_r2,
    bottom=own_r2,
    color=C2, width=BAR_W,
    edgecolor="white", linewidth=1.2,
    alpha=0.85,
    zorder=3,
)

for x_pos, total in zip(X_R2, total_r2):
    ax2.text(
        x_pos, total + 0.6, f"{total}%",
        ha="center", va="bottom",
        fontweight="bold", fontsize=FONTANN,
    )

for x_pos, own, t in zip(X_R2, own_r2, trans_r2):
    if t >= 2:
        ax2.text(
            x_pos, own + t / 2,
            f"+{t}%",
            ha="center", va="center",
            fontsize=9, color="white", fontweight="bold",
        )

winner_pos = X_R2[int(np.argmax(total_r2))]
winner_val = max(total_r2)
ax2.text(
    winner_pos, winner_val + 3.5,
    "Winner",
    ha="center", va="bottom",
    fontsize=9, color="#333333", style="italic",
)

# Mark the empty position with a subtle note
ax2.text(
    1, 1.5, "Eliminated",
    ha="center", va="bottom",
    fontsize=8.5, color="#999999", style="italic",
)

ax2.set_title("Round 2", fontsize=14, fontweight="bold", pad=8)
ax2.set_ylabel("Vote share (%)", fontsize=11)
ax2.set_ylim(0, YLIM)
ax2.set_xlim(*XLIM)
ax2.set_xticks(X_ALL)
ax2.set_xticklabels(TICK_LABELS, fontsize=11)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)
ax2.yaxis.grid(True, linestyle=":", linewidth=0.7, color="#cccccc", zorder=0)
ax2.set_axisbelow(True)

trans_patch = mpatches.Patch(color=C2, alpha=0.85, label="Votes transferred from Party 2")
ax2.legend(handles=[trans_patch], fontsize=9, loc="upper right")

# ── Overall title ─────────────────────────────────────────────────────────────
# fig.suptitle(
#     "Illustrative Vote Transfer in a Two-Round Election",
#     fontsize=15, fontweight="bold",
# )

# ── Save ──────────────────────────────────────────────────────────────────────
out = "outputs/vote_transfer_example.png"
plt.savefig(out, dpi=160, bbox_inches="tight")
print(f"Saved → {out}")
plt.show()
