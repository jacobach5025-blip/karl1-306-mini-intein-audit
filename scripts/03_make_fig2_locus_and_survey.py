#!/usr/bin/env python3
"""03_make_fig2_locus_and_survey.py — Figure 2: KARL-1 NrdA locus (1,308-nt in-frame
insertion) and the 73-genome Acinetobacter phage survey (+1 Cys 60/60).

Panels:
  A  KARL-1 NrdA locus (NC_049441.1, 1-based): frag1 (N-extein 286 aa + 12-aa N-intein
     + stop), 879-nt gap with the DUF7487 ORF (YP_009881479.1), frag2 (130-aa C-intein
     + 517-aa C-extein); insertion 41,811-43,118 = 1,308 nt = 36+3+879+390, in-frame
     before NrdA codon 287; +1 Cys131 (TGT, 43,119-43,121). Below: the virtual 803-aa
     spliced product (286 + 517 aa; 796/803 = 99.1 % identical to an intact homolog).
  B  73 Acinetobacter phage genomes >= 120 kb: 60/73 carry the insertion-site motif
     ...CSQGGIRK..., +1 Cys 60/60; 59 intact (56x803, 2x804, 1x750 aa); the only split
     NrdA is KARL-1 (1/73); 13 genomes have no insertion-site motif.
  C  The 20-aa +1 context of the 60 motif-positive genomes (7 distinct contexts, 60
     sequences); +1 position (column 6) is Cys in all 60.

Reads results/phase1_survey_summary.json (recomputed by scripts/phase1/analyze_survey.py
from the 73 GenBank genomes in research/intein-306/data/phage_survey/).
Writes figures/fig2_karl1_locus_and_phage_survey.png (300 dpi) and .pdf.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")

surv = json.load(open(os.path.join(RES, "phase1_survey_summary.json")))

TEAL = "#2B6654"
TEAL_L = "#9CC9B8"
ORANGE = "#C8553D"
PURPLE = "#7B4FA0"
GOLD = "#C8A45C"
INK = "#1F2937"
GREY = "#B9C2CC"
GREY_L = "#E7EBEF"
NAVY = "#1B2A41"

fig = plt.figure(figsize=(13.2, 8.9))
gs = fig.add_gridspec(2, 2, height_ratios=[0.92, 1.18], width_ratios=[0.98, 1.10],
                      left=0.040, right=0.985, top=0.925, bottom=0.060, hspace=0.20, wspace=0.10)

# =====================================================================  A : locus
axA = fig.add_subplot(gs[0, :])
axA.set_xlim(40_780, 44_900)
axA.set_ylim(-1.55, 2.55)
axA.axis("off")

y0 = 1.00
h = 0.54
segs = [
    (40_953, 41_810, TEAL_L, "N-extein 286 aa", INK),
    (41_811, 41_846, ORANGE, "", "white"),
    (41_847, 41_849, "#333333", "", "white"),
    (41_850, 42_728, GREY_L, "gap 879 nt", "#555555"),
    (42_729, 43_118, ORANGE, "C-intein 130 aa", "white"),
    (43_119, 44_669, TEAL_L, "C-extein 517 aa", INK),
    (44_670, 44_672, "#333333", "", "white"),
]
for s, e, c, lab, tc in segs:
    axA.add_patch(Rectangle((s, y0), e - s + 1, h, facecolor=c, edgecolor="white", lw=0.8))
    if lab:
        fs = 7.2 if (e - s) > 120 else 6.4
        axA.text((s + e) / 2.0, y0 + h / 2.0, lab, ha="center", va="center", fontsize=fs, color=tc,
                 fontweight="bold" if c == ORANGE else "normal")

# N12 label (too narrow to fit inside the 36-nt block)
axA.annotate("N12 · 12 aa (36 nt)\n41,811–41,846 · Cys1 = TGC",
             xy=(41_828, y0 - 0.02), xytext=(40_940, y0 - 0.62), fontsize=6.5, color=ORANGE,
             ha="left", va="top", arrowprops=dict(arrowstyle="->", lw=0.8, color=ORANGE))
axA.annotate("stop TAA", xy=(41_848, y0 - 0.02), xytext=(41_210, y0 - 0.30), fontsize=6.0,
             color="#444444", ha="left", va="top", arrowprops=dict(arrowstyle="->", lw=0.6, color="#666666"))

# gap ORF below the gap
axA.add_patch(FancyArrowPatch((41_849, y0 - 0.86), (42_748, y0 - 0.86), arrowstyle="-|>",
                              mutation_scale=9, lw=1.1, color=PURPLE))
axA.text(42_298, y0 - 0.98, "YP_009881479.1 (41,849–42,748; 299 aa · DUF7487, PF24308) — gap ORF, not a nuclease",
         ha="center", va="top", fontsize=6.6, color=PURPLE)

# +1 Cys marker
axA.add_patch(Rectangle((43_119, y0 - 0.07), 3, h + 0.14, facecolor="none", edgecolor=GOLD, lw=1.8, zorder=5))
axA.annotate("+1 = Cys131 (TGT, 43,119–43,121)\n= conserved Cys287 of intact NrdA",
             xy=(43_124, y0 + h + 0.02), xytext=(43_520, y0 + h + 0.52), fontsize=6.6, color="#7A5A1E",
             arrowprops=dict(arrowstyle="->", lw=0.8, color=GOLD), va="bottom")

# bracket over the 1,308-nt insertion
xb0, xb1 = 41_811, 43_118
yb = y0 + h + 0.20
axA.add_patch(FancyArrowPatch((xb0, yb), (xb1, yb), arrowstyle="<->", mutation_scale=8, lw=1.2, color=ORANGE))
axA.plot([xb0, xb0], [y0 + h, yb], color=ORANGE, lw=0.8, ls=":")
axA.plot([xb1, xb1], [y0 + h, yb], color=ORANGE, lw=0.8, ls=":")
axA.text((xb0 + xb1) / 2.0, yb + 0.14,
         "1,308 nt in-frame insertion = 36 (N12) + 3 (stop) + 879 (gap) + 390 (C-intein) = 436 codons",
         ha="center", va="bottom", fontsize=7.5, color=ORANGE, fontweight="bold")
axA.text((xb0 + xb1) / 2.0, yb + 0.44,
         "inserted before NrdA codon 287 · error vs conjecture (1,308 nt) = 0",
         ha="center", va="bottom", fontsize=6.8, color="#555555")

axA.text(40_970, y0 + h + 0.10, "YP_009881478.1 (frag1, 298 aa + stop)", ha="left", va="bottom",
         fontsize=6.8, color=NAVY)
axA.text(44_660, y0 + h + 0.10, "YP_009881480.1 (frag2, 647 aa + stop)", ha="right", va="bottom",
         fontsize=6.8, color=NAVY)

# virtual spliced product (803 aa) in an inset axis at the bottom of panel A
axP = axA.inset_axes([0.0, 0.02, 1.0, 0.20], transform=axA.transAxes)
axP.set_xlim(0, 803)
axP.set_ylim(0, 1)
axP.axis("off")
axP.add_patch(Rectangle((0, 0.28), 286, 0.48, facecolor=TEAL_L, edgecolor="white"))
axP.add_patch(Rectangle((286, 0.28), 517, 0.48, facecolor=TEAL, edgecolor="white"))
axP.text(143, 0.52, "N-extein 1–286", ha="center", va="center", fontsize=7.0, color=INK)
axP.text(286 + 517 / 2, 0.52, "C-extein 287–803  (starts at +1 Cys287)", ha="center", va="center",
         fontsize=7.0, color="white")
axP.plot([286], [0.82], marker="v", ms=5, color=GOLD)
axP.text(286, 0.90, "splice junction 286|287 (Cys287)", ha="center", va="bottom", fontsize=6.6,
         color="#7A5A1E")
axP.text(803, 0.02,
         "virtual trans-splicing product: 803 aa · 796/803 = 99.1 % identical to intact homolog UYL85993.1 (OP585103), 0 indels",
         ha="right", va="bottom", fontsize=6.6, color="#333333")
axP.text(0, 0.02, "virtual spliced NrdA  ", ha="left", va="bottom", fontsize=6.9, color=NAVY,
         fontweight="bold")

axA.text(40_790, 2.50, "A  KARL-1 NrdA locus (NC_049441.1 / MH713599.1, 1-based): 1,308-nt in-frame insertion",
         ha="left", va="top", fontsize=9.6, fontweight="bold", color=NAVY)

# =====================================================================  B : 73-genome waffle
axB = fig.add_subplot(gs[1, 0])
axB.axis("off")
n_total = surv["genomes_total"]
n_intact = surv["intact"]
n_split = len(surv["split"])
n_nomotif = n_total - surv["genomes_with_insertion_site_motif_CSQGGIRK"]

cells = [("intact", TEAL, INK)] * n_intact + [("split", ORANGE, "white")] * n_split + \
        [("none", GREY, "#555555")] * n_nomotif
cols = 10
nrows = int(np.ceil(n_total / cols))
for k, (kind, col, tc) in enumerate(cells):
    r, c = divmod(k, cols)
    x = c
    y = nrows - 1 - r
    axB.add_patch(Rectangle((x, y), 0.92, 0.92, facecolor=col, edgecolor="white", lw=1.2))
    if kind == "split":
        axB.text(x + 0.46, y + 0.46, "K", ha="center", va="center", fontsize=7.0, color=tc, fontweight="bold")

# legend inside the axes, to the right of the 10-column tile grid
lx = cols + 1.0
axB.add_patch(Rectangle((lx, nrows - 1.05), 0.92, 0.92, facecolor=TEAL, edgecolor="white"))
axB.text(lx + 1.35, nrows - 0.59, f"intact NrdA: {n_intact} genomes", va="center", fontsize=7.4, color=INK)
axB.text(lx + 1.35, nrows - 1.32, "56×803 aa · 2×804 · 1×750", va="center", fontsize=6.4, color="#555555")
axB.add_patch(Rectangle((lx, nrows - 2.55), 0.92, 0.92, facecolor=ORANGE, edgecolor="white"))
axB.text(lx + 1.35, nrows - 2.09, "split NrdA: 1 (KARL-1)", va="center", fontsize=7.4, color=INK)
axB.text(lx + 1.35, nrows - 2.82, "the only split among 73 genomes", va="center", fontsize=6.4, color="#555555")
axB.add_patch(Rectangle((lx, nrows - 4.05), 0.92, 0.92, facecolor=GREY, edgecolor="white"))
axB.text(lx + 1.35, nrows - 3.59, f"no insertion-site motif: {n_nomotif}", va="center", fontsize=7.4, color=INK)
axB.text(lx + 1.35, nrows - 4.32, "other RNR type / no hit", va="center", fontsize=6.4, color="#555555")
axB.text(lx, nrows - 5.25, "Each tile = 1 genome", va="center", fontsize=6.3, color="#777777", style="italic")

axB.set_xlim(-0.3, 18.9)
axB.set_ylim(-2.6, nrows + 1.55)
axB.set_aspect("equal")
axB.text(-0.3, nrows + 1.50, "B  73 Acinetobacter phage genomes (≥120 kb): insertion-site survey",
         ha="left", va="top", fontsize=9.6, fontweight="bold", color=NAVY)
axB.text(-0.3, -0.35,
         "60/73 carry the insertion-site motif …CSQGGIRK…  →  +1 residue = Cys in 60/60 (100 %)\n"
         "59 intact NrdA (all with +1 Cys) + KARL-1 split (1/73) + 13 no motif (60 + 13 = 73)",
         ha="left", va="top", fontsize=7.0, color=INK)

# =====================================================================  C : +1 context
axC = fig.add_subplot(gs[1, 1])
axC.axis("off")
ctx = sorted(surv["context_counts"], key=lambda x: -x[1])
nrow = len(ctx)
axC.set_xlim(0, 12.6)
axC.set_ylim(-1.0, nrow + 1.5)
row_h = 1.0
for i, (seq, cnt) in enumerate(ctx):
    y = (nrow - 1 - i) * row_h
    is_karl = seq.startswith("VLTHNC")
    if is_karl:
        axC.add_patch(Rectangle((0.05, y - 0.40), 12.35, 0.80, facecolor="#FBF3E2", edgecolor=GOLD, lw=0.8))
    for j, ch in enumerate(seq):
        x = 0.35 + j * 0.27
        if j == 5:
            axC.add_patch(Rectangle((x - 0.035, y - 0.34), 0.26, 0.68, facecolor=GOLD, edgecolor="none", zorder=1))
            axC.text(x + 0.095, y, ch, ha="center", va="center", fontsize=8.2, family="DejaVu Sans Mono",
                     color="white", fontweight="bold", zorder=2)
        else:
            col = "#7A5A1E" if (is_karl and j < 5) else INK
            axC.text(x + 0.095, y, ch, ha="center", va="center", fontsize=8.2, family="DejaVu Sans Mono",
                     color=col, zorder=2)
    bx = 6.10
    bw = cnt / 33.0 * 3.3
    axC.add_patch(Rectangle((bx, y - 0.22), bw, 0.44, facecolor=TEAL if not is_karl else ORANGE, edgecolor="none"))
    axC.text(bx + bw + 0.12, y, f"×{cnt}", ha="left", va="center", fontsize=7.2, color=INK)
    if is_karl:
        axC.text(bx + bw + 0.60, y, "← KARL-1 (C-intein …VLTHN + +1 Cys)", ha="left", va="center",
                 fontsize=6.3, color="#7A5A1E")

axC.annotate("+1 = Cys (position 6)", xy=(1.86, (nrow - 1) * row_h + 0.48),
             xytext=(1.86, (nrow - 1) * row_h + 1.28), ha="center", va="bottom", fontsize=6.8, color="#7A5A1E",
             arrowprops=dict(arrowstyle="->", lw=0.8, color=GOLD))
axC.text(0.05, nrow + 1.45, "C  +1 context (20 aa) of the 60 motif-positive genomes",
         ha="left", va="top", fontsize=9.6, fontweight="bold", color=NAVY)
axC.text(0.05, -0.42,
         "7 distinct contexts — +1 residue (gold) = Cys in 60/60 genomes; no other residue observed at +1.\n"
         "Left of +1: …VHS (intact) or …HN/VH (C-intein edge) ; right of +1: CSQGGIRKGS… = conserved NrdA C-extein.",
         ha="left", va="top", fontsize=6.6, color="#555555")

fig.suptitle("Figure 2 · KARL-1 12-aa N-intein locus — 1,308-nt in-frame insertion and 73-genome Acinetobacter phage survey (+1 Cys 60/60)",
             fontsize=10.4, fontweight="bold", x=0.01, ha="left", y=0.992)
fig.text(0.01, 0.012,
         "Source: RefSeq NC_049441.1 / GenBank MH713599.1 (166,560 bp) and 73 Acinetobacter phage complete genomes ≥120 kb (GenBank, deduplicated); "
         "recomputed by scripts/phase1/analyze_survey.py → results/phase1_survey_summary.json. Coordinates are 1-based.",
         fontsize=6.5, color="#555555")

out_png = os.path.join(FIG, "fig2_karl1_locus_and_phage_survey.png")
out_pdf = os.path.join(FIG, "fig2_karl1_locus_and_phage_survey.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
