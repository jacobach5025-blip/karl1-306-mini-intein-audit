#!/usr/bin/env python3
"""04_make_fig3_catalytic_geometry_rmsd.py — Figure 3: catalytic triad geometry and
split-vs-fused C-alpha RMSD for Claude Conjecture #306 (KARL-1 12-aa N-intein).

Panels:
  A  Cys1-Asp (CA-CA), Cys1-His (SG-ND1) and Cys1-Asn (CA-CA) distance distributions
     for the four AF3 runs (5 models each; bar = mean).
  B  Per-residue C-alpha deviation (A) between the split N12 complex m0 and the fused
     142-aa reference m0 after Kabsch superposition of all 142 matched C-alpha atoms
     (thin line = m0-m0; dashed = mean over the 25 N12 x FUSED pairs; band = 25-pair
     max). N12 region 1-12 shaded; the only large deviation is the junction residue
     13 (C-intein Met1, 6.20 A).
  C  5x5 matrix of 142-C-alpha Kabsch RMSD between the five split N12 models (rows)
     and the five fused models (columns).

Reads results/af3_20model_table.csv and .json; writes
figures/fig3_catalytic_triad_geometry_and_rmsd.png (300 dpi) and .pdf.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")

df = pd.read_csv(os.path.join(RES, "af3_20model_table.csv"))
tab = json.load(open(os.path.join(RES, "af3_20model_table.json")))

ORDER = ["N12", "FUSED", "VIDAL", "SCR"]
SHORT = {"N12": "N12×C130 (test)", "FUSED": "N12+C130 fused", "VIDAL": "VidaL N16×C123",
         "SCR": "scramble12×C130"}
COL = {"N12": "#1B7837", "FUSED": "#4C78A8", "VIDAL": "#E08214", "SCR": "#7B4FA0"}
NAVY = "#1B2A41"
INK = "#1F2937"

fig = plt.figure(figsize=(12.8, 8.4))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.0], width_ratios=[1.45, 1.0],
                      left=0.055, right=0.975, top=0.905, bottom=0.095, hspace=0.36, wspace=0.22)

# ---------------------------------------------------------------- A : geometry
axA = fig.add_subplot(gs[0, 0])
metrics = [("cys_ca_asp_ca_A", "Cys(CA) – Asp(CA)\n(block F)"),
           ("cys_sg_his_nd1_A", "Cys(SG) – His(ND1)\n(block B)"),
           ("cys_ca_asn_ca_A", "Cys(CA) – Asn(CA)\n(block G, C-terminal HN)")]
rng = np.random.default_rng(11)
offs = {"N12": -0.27, "FUSED": -0.09, "VIDAL": 0.09, "SCR": 0.27}
for gi, (col, lab) in enumerate(metrics):
    for run in ORDER:
        v = df[df.run == run][col].astype(float).values
        x = gi + offs[run] + rng.uniform(-0.045, 0.045, len(v))
        axA.scatter(x, v, s=26, color=COL[run], edgecolors="white", linewidths=0.5, zorder=3)
        axA.plot([gi + offs[run] - 0.075, gi + offs[run] + 0.075], [v.mean(), v.mean()],
                 color=COL[run], lw=1.5, zorder=2)
axA.set_xticks(range(len(metrics)))
axA.set_xticklabels([m[1] for m in metrics], fontsize=7.6)
axA.set_ylabel("distance (Å)", fontsize=8.4)
axA.set_ylim(0, 17.2)
axA.set_title("A  Catalytic-site geometry: Cys1 – Asp – His – Asn (5 models per run)", loc="left",
              fontweight="bold", fontsize=9.6)
axA.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    axA.spines[s].set_visible(False)
handles = [plt.Line2D([0], [0], marker="o", ls="", color=COL[r], markeredgecolor="white",
                      markersize=6.5, label=SHORT[r]) for r in ORDER]
axA.legend(handles=handles, loc="upper left", fontsize=6.9, frameon=False, ncol=2)
axA.text(0.015, 0.015, "N12 vs scramble (paired, 5/5): CA–Asp −7.33 Å · SG–His −9.02 Å · CA–Asn −6.17 Å",
         transform=axA.transAxes, fontsize=6.7, color="#333333", va="bottom")
axA.text(0.015, 0.070,
         "Scramble docks on the same β-sheet edge (10–11 peptide residues ≤4.5 Å,\n"
         "15–16 backbone H-bonds) but its Cys4 sits 11.9–12.1 Å from Asp107\n"
         "→ the catalytic geometry collapses by 6–9 Å despite ipTM 0.74–0.77.",
         transform=axA.transAxes, fontsize=6.3, color="#555555", va="bottom")

# ---------------------------------------------------------------- B : per-residue deviation
axB = fig.add_subplot(gs[1, :])
pr = tab["per_residue_deviation_N12_vs_FUSED"]
res = np.array([x["fused_res"] for x in pr])
dev = np.array([x["dev_m0_m0_A"] for x in pr])
dev_mean = np.array([x["dev_25pair_mean_A"] for x in pr])
dev_max = np.array([x["dev_25pair_max_A"] for x in pr])
axB.add_patch(Rectangle((0.5, 0), 12, 7.2, facecolor="#E3F0E8", edgecolor="none", zorder=0))
axB.fill_between(res, dev_mean, dev_max, color=COL["N12"], alpha=0.18, lw=0, zorder=1)
axB.plot(res, dev, color=COL["N12"], lw=1.25, zorder=3, label="N12 m0 vs FUSED m0 (142 Cα)")
axB.plot(res, dev_mean, color="#666666", lw=0.8, ls="--", zorder=2, label="mean over 25 N12 × FUSED pairs")
axB.axhline(0.62, color="#888888", ls=":", lw=0.9)
axB.text(141.5, 0.66, "m0–m0 142-Cα RMSD = 0.620 Å", ha="right", va="bottom", fontsize=6.8, color="#555555")
axB.annotate("fused res 13 = C-intein Met1\n(junction): 6.20 Å",
             xy=(13, 6.195), xytext=(24, 5.75), fontsize=7.0, color="#7A5A1E",
             arrowprops=dict(arrowstyle="->", lw=0.8, color="#C8A45C"))
axB.annotate("fused res 12 (N12 Val12): 1.42 Å", xy=(12, 1.423), xytext=(24, 3.0), fontsize=6.6, color="#555555",
             arrowprops=dict(arrowstyle="->", lw=0.7, color="#999999"))
axB.text(6.5, 7.02, "N12 (fused 1–12)", ha="center", va="top", fontsize=6.9, color="#1B5A3A")
axB.text(78, 7.02, "C-intein (fused 13–142)", ha="center", va="top", fontsize=6.9, color=NAVY)
axB.text(0.992, 0.80, "excluding res 13: RMSD = 0.340 Å  ·  excluding res 11–15: 0.297 Å  ·  mean per-residue deviation 0.313 Å",
         transform=axB.transAxes, ha="right", va="top", fontsize=6.7, color="#333333")
axB.set_xlim(0.5, 142.5)
axB.set_ylim(0, 7.2)
axB.set_xlabel("fused construct residue index (1–12 = N12, 13–142 = C-intein 1–130)", fontsize=8.2)
axB.set_ylabel("Cα deviation after Kabsch fit (Å)", fontsize=8.4)
axB.set_title("B  Split N12 complex vs fused 142-aa reference: per-residue Cα deviation (142 matched Cα atoms)",
              loc="left", fontweight="bold", fontsize=9.6)
axB.grid(axis="y", alpha=0.14)
for s in ("top", "right"):
    axB.spines[s].set_visible(False)
axB.legend(loc="upper right", bbox_to_anchor=(0.995, 0.99), fontsize=6.7, frameon=False)

# ---------------------------------------------------------------- C : 5x5 RMSD matrix (inset in top-right)
axC = fig.add_subplot(gs[0, 1])
M = np.array(tab["kabsch"]["N12_vs_FUSED_142CA_RMSD"])
im = axC.imshow(M, cmap="viridis_r", vmin=0.55, vmax=0.65)
for i in range(5):
    for j in range(5):
        axC.text(j, i, f"{M[i, j]:.3f}", ha="center", va="center", fontsize=7.0,
                 color="white" if M[i, j] < 0.60 else "black")
axC.set_xticks(range(5)); axC.set_yticks(range(5))
axC.set_xticklabels([f"F{i}" for i in range(5)], fontsize=7.2)
axC.set_yticklabels([f"N{i}" for i in range(5)], fontsize=7.2)
axC.set_ylabel("N12 (split) model", fontsize=8.0)
axC.set_title("C  N12(split) vs FUSED — 5×5 Cα RMSD (Å)", loc="left", fontweight="bold", fontsize=9.6)
cb = fig.colorbar(im, ax=axC, fraction=0.046, pad=0.03)
cb.ax.tick_params(labelsize=6.5)
axC.set_xlabel("FUSED model", fontsize=8.0)
axC.text(0.0, -0.20,
         "All 25 pairs: 0.577–0.638 Å; m0–m0 0.620 Å.\n"
         "Within-run 5×5: N12 0.117–0.219 · FUSED 0.067–0.122\n"
         "VidaL 0.103–0.176 · scramble 0.129–0.250 Å.",
         transform=axC.transAxes, ha="left", va="top", fontsize=6.3, color="#555555")

fig.suptitle("Figure 3 · Catalytic-triad geometry and split-vs-fused structural congruence — KARL-1 12-aa N-intein × C-intein (20 AF3 models)",
             fontsize=10.2, fontweight="bold", x=0.01, ha="left", y=0.992)
fig.text(0.01, 0.008,
         "All distances and RMSDs recomputed from AF3 mmCIF coordinates (scripts/01_analyze_af3_20models.py → results/af3_20model_table.json). "
         "The five models of each job share one seed and are not independent biological replicates.",
         fontsize=6.5, color="#555555")

out_png = os.path.join(FIG, "fig3_catalytic_triad_geometry_and_rmsd.png")
out_pdf = os.path.join(FIG, "fig3_catalytic_triad_geometry_and_rmsd.pdf")
fig.savefig(out_png, dpi=300)
fig.savefig(out_pdf)
plt.close(fig)
print("wrote", out_png, out_pdf)
