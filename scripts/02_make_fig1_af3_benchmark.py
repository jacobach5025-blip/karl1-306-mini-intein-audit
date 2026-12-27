#!/usr/bin/env python3
"""02_make_fig1_af3_benchmark.py — Figure 1: four-run, 20-model AF3 benchmark for
Claude Conjecture #306 (KARL-1 12-aa N-intein).

Panels (one point per model, 5 models per run):
  A  ipTM (interface confidence; FUSED is a single-chain monomer -> no ipTM)
  B  peptide pLDDT (C-alpha mean of the 12-aa N12 / scramble, the 16-aa VidaL N16,
     and residues 1-12 of the 142-aa fused reference)
  C  cross-chain PAE minimum (Angstrom; lower = better; FUSED monomer has no
     inter-chain PAE — its within-chain PAE minimum is 0.76 A)
  D  Cys(CA) - Asp(CA)
  E  Cys(SG) - His(ND1)
  F  Cys(CA) - Asn(CA)

Reads results/af3_20model_table.csv and writes
figures/fig1_af3_4run_20model_benchmark.png (300 dpi) and .pdf.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(os.path.join(RES, "af3_20model_table.csv"))

ORDER = ["N12", "FUSED", "VIDAL", "SCR"]
SHORT = {"N12": "KARL-1 N12×C130\n(test, 30601)", "FUSED": "N12+C130 fused\n(142 aa, 30603)",
         "VIDAL": "VidaL N16×C123\n(pos. ctrl, 30604)", "SCR": "scramble12×C130\n(neg. ctrl, 30602)"}
COL = {"N12": "#1B7837", "FUSED": "#4C78A8", "VIDAL": "#E08214", "SCR": "#7B4FA0"}


def strip_panel(ax, col, title, ylabel, ylim, fmt="{:.2f}", note=None,
                na_text=None, annotate=None, hlines=None):
    rng = np.random.default_rng(7)
    for i, run in enumerate(ORDER):
        v = df[df.run == run][col].astype(float).values
        v = v[~np.isnan(v)]
        if len(v) == 0:
            if na_text:
                ax.text(i, sum(ylim) / 2.0, na_text, ha="center", va="center", fontsize=6.8,
                        color="#666666", rotation=90)
            continue
        x = i + rng.uniform(-0.14, 0.14, len(v))
        ax.scatter(x, v, s=34, color=COL[run], edgecolors="white", linewidths=0.7, zorder=3)
        ax.plot([i - 0.23, i + 0.23], [np.mean(v), np.mean(v)], color=COL[run], lw=1.8, zorder=2)
    if hlines:
        for y, lab in hlines:
            ax.axhline(y, color="#888888", ls="--", lw=0.8)
            if lab:
                ax.text(3.42, y, lab, ha="right", va="bottom", fontsize=6.2, color="#666666")
    ticks, labels = [], []
    for i, run in enumerate(ORDER):
        v = df[df.run == run][col].astype(float).values
        v = v[~np.isnan(v)]
        ticks.append(i)
        if len(v):
            labels.append(SHORT[run] + "\n" + (f"{v.min():.2f}–{v.max():.2f}" if fmt == "{:.2f}"
                                               else f"{v.min():.1f}–{v.max():.1f}"))
        else:
            labels.append(SHORT[run] + "\nN/A")
    ax.set_xticks(ticks)
    ax.set_xticklabels(labels, fontsize=6.6)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.3)
    ax.set_ylabel(ylabel, fontsize=8.2)
    ax.set_ylim(*ylim)
    if annotate:
        ax.text(0.015, 0.985, annotate, transform=ax.transAxes, va="top", ha="left",
                fontsize=6.6, color="#333333")
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig, axes = plt.subplots(2, 3, figsize=(12.6, 8.2))

ax = axes[0, 0]
strip_panel(ax, "iptm", "A  Interface confidence (ipTM)", "ipTM", ylim=(0, 1.42), fmt="{:.2f}",
            na_text="monomer · no ipTM",
            hlines=[(0.8, "0.8 high"), (0.5, "0.5 low-conf.")],
            annotate="N12 vs scramble: mean +0.184 (5/5 higher)\nN12 vs VidaL: +0.012 (0.94–0.95 vs 0.93)")

ax = axes[0, 1]
strip_panel(ax, "peptide_plddt_ca_mean", "B  Peptide pLDDT (Cα mean)", "pLDDT", ylim=(60, 121),
            fmt="{:.1f}", hlines=[(70, "70 confident")],
            annotate="N12 98.70–98.74 · VidaL 97.19–97.24\nscramble 80.59–84.20 (N12 − scramble +16.2)")

ax = axes[0, 2]
strip_panel(ax, "pae_min_crosschain_A", "C  Cross-chain PAE minimum", "PAE min (Å)", ylim=(0, 3.5),
            fmt="{:.2f}", na_text="monomer · no inter-chain PAE",
            annotate="lower = better; N12 − scramble: mean −1.14 Å (5/5)\nFUSED monomer within-chain PAE min = 0.76 Å")

ax = axes[1, 0]
strip_panel(ax, "cys_ca_asp_ca_A", "D  Cys(CA) – Asp(CA)  [block F]", "distance (Å)", ylim=(0, 18.0),
            fmt="{:.2f}", hlines=[(4.7, "N12 band 4.65–4.76")],
            annotate="N12 − scramble: mean −7.33 Å (5/5)\nN12 4.65–4.76 · VidaL 4.75–4.94 · fused 4.59–4.84")

ax = axes[1, 1]
strip_panel(ax, "cys_sg_his_nd1_A", "E  Cys(SG) – His(ND1)  [block B]", "distance (Å)", ylim=(0, 20.5),
            fmt="{:.2f}", hlines=[(6.1, "N12 band 6.02–6.15")],
            annotate="N12 − scramble: mean −9.02 Å (5/5)\nN12 6.02–6.15 · VidaL 5.97–6.26 · fused 5.61–5.88")

ax = axes[1, 2]
strip_panel(ax, "cys_ca_asn_ca_A", "F  Cys(CA) – Asn(CA)  [block G, C-HN]", "distance (Å)", ylim=(0, 19.5),
            fmt="{:.2f}", hlines=[(7.8, "N12 band 7.78–7.82")],
            annotate="N12 − scramble: mean −6.17 Å (5/5)\nN12 7.78–7.82 · VidaL 6.78–7.32 · fused 7.45–7.81")

fig.suptitle("Figure 1 · Four-run, 20-model AlphaFold Server benchmark — KARL-1 12-aa N-intein (CLTPDTKVEILV) docked to the 130-aa C-intein\n"
             "vs fused 142-aa reference, VidaL N16×C123 positive control, and composition-matched scramble12 (LLTCVTVIDPEK) negative control",
             fontsize=10.0, fontweight="bold", x=0.01, ha="left", y=0.995)
fig.text(0.01, 0.010,
         "One point per model (n = 5 per seed/job; the five models are one seed, not independent replicates). Bar = mean.\n"
         "ipTM/pTM: AF3 summary_confidences; pLDDT: Cα mean from mmCIF B-factor; distances: Cα–Cα or SG–ND1 heavy-atom distance recomputed from mmCIF (scripts/01_analyze_af3_20models.py).",
         fontsize=6.5, color="#555555")
fig.tight_layout(rect=(0, 0.04, 1, 0.94))
out_png = os.path.join(FIG, "fig1_af3_4run_20model_benchmark.png")
out_pdf = os.path.join(FIG, "fig1_af3_4run_20model_benchmark.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
