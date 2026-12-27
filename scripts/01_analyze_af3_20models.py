#!/usr/bin/env python3
"""01_analyze_af3_20models.py — independent recomputation of the four-run, 20-model
AlphaFold Server (AF3) benchmark for Claude Conjecture #306 (KARL-1 12-aa N-intein).

Runs (each 5 models, 0-4):
  N12     af3_Cintein_N12         KARL-1 C-intein (130 aa) + N12 peptide CLTPDTKVEILV      seed 30601  (test)
  SCR     af3_Cintein_scramble12  KARL-1 C-intein (130 aa) + scramble12 LLTCVTVIDPEK       seed 30602  (composition-matched negative control)
  FUSED   af3_fused_142aa         KARL-1 N12 + C-intein fused, single chain 142 aa          seed 30603  (reference)
  VIDAL   af3_vidal_poscontrol    VidaL C-intein (123 aa) + N16 peptide CLPKEAVVQIRLTKKG   seed 30604  (positive control)

All metrics are recomputed from the raw AF3 output (summary_confidences_*.json,
model_*.cif coordinates, *_job_request.json).  The raw AF3 outputs are NOT
redistributed (AlphaFold Server Output Terms of Use); point --af3-root at the
folder that holds the four run directories (default: ../../../research/intein-306).

Definitions
-----------
* ipTM / pTM / ranking_score / has_clash / fraction_disordered: read verbatim from
  summary_confidences_*.json.  A single-chain job (FUSED) has no ipTM (None).
* Cross-chain PAE minimum: min of the two off-diagonal entries of
  summary_confidences["chain_pair_pae_min"] (A->B and B->A).  FUSED is monomeric,
  so the cross-chain value is None; its within-chain PAE minimum (diagonal, 0.76 A)
  is stored as pae_min_within_A.
* pLDDT: mean over C-alpha atoms (B_iso_or_equiv in the mmCIF).
  - peptide_plddt_ca_mean: N12 / scramble 12 / VidaL N16 / FUSED residues 1-12.
  - chainA_plddt_ca_mean: C-intein chain A (for FUSED: residues 13-142).
  - all_plddt_ca_mean: every residue of the model.
* Catalytic geometry (all distances in A):
  - cys_ca_asp_ca: C-alpha of the N-intein Cys (N12 Cys1 / scramble Cys4 / VidaL
    N-intein Cys1 / fused Cys1) to the block-F Asp C-alpha
    (KARL-1 C-intein Asp107 -> fused Asp119; VidaL Asp104).
  - cys_sg_his_nd1: S-gamma of the same Cys to ND1 of the block-B His
    (KARL-1 His60 -> fused His72; VidaL His61).
  - cys_ca_asn_ca: C-alpha of the same Cys to the block-G Asn C-alpha
    (KARL-1 Asn130 -> fused Asn142; VidaL Asn123).
* Interface (2-chain runs only): minimum heavy-atom distance between chain B
  (peptide) and chain A (C-intein); number of peptide residues with any heavy atom
  <= 4.5 A from chain A; number of peptide-backbone-to-C-intein-backbone N/O
  atom pairs <= 3.5 A (H-bond proxy); number of chain-A residues contacted <= 4.5 A.
* Peptide backbone: beta-extended residue = interior peptide residue (2..n-1) with
  -160 <= phi <= -50 and 100 <= psi <= 180 degrees.
* Kabsch C-alpha RMSD:
  - within-run 5x5 over all C-alpha atoms of the run (142 / 142 / 139 / 142).
  - N12 (split) vs FUSED 5x5 over 142 matched C-alpha atoms
    (chain B 1-12 -> fused 1-12; chain A 1-130 -> fused 13-142).
  - N12 vs FUSED restricted to C-intein (130) and N12 peptide (12) separately.
  - per-residue C-alpha deviation for N12 m0 vs FUSED m0 after the 142-CA fit,
    and its 5x5 (25-pair) mean/max envelope.

Outputs (results/):
  af3_20model_table.csv
  af3_20model_table.json
  af3_summary.json
  verified_numbers.json
"""
from __future__ import annotations

import argparse
import csv
import glob
import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
WS = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
DEFAULT_AF3_ROOT = os.path.join(WS, "research", "intein-306")

RUNS = [
    # key, folder, label, file prefix, seed, chainA, nA, chainB, nB,
    # cys_chain, cys_res, his_res, asp_res, asn_res, kind
    dict(key="N12", folder="af3_Cintein_N12", prefix="fold_karl1_cintein130_n12peptide",
         label="KARL1 C-intein(130) + N12 peptide CLTPDTKVEILV (test)", seed="30601",
         chainA="A", nA=130, chainB="B", nB=12, cys_chain="B", cys_res=1,
         his_res=60, asp_res=107, asn_res=130, kind="complex"),
    dict(key="SCR", folder="af3_Cintein_scramble12", prefix="fold_karl1_cintein130_n12scramble",
         label="KARL1 C-intein(130) + scramble12 LLTCVTVIDPEK (composition-matched negative control)", seed="30602",
         chainA="A", nA=130, chainB="B", nB=12, cys_chain="B", cys_res=4,
         his_res=60, asp_res=107, asn_res=130, kind="complex"),
    dict(key="FUSED", folder="af3_fused_142aa", prefix="fold_karl1_intein_fused_142aa",
         label="KARL1 N12 + C-intein fused 142 aa (single-chain reference)", seed="30603",
         chainA="A", nA=142, chainB=None, nB=12, cys_chain="A", cys_res=1,
         his_res=72, asp_res=119, asn_res=142, kind="monomer"),
    dict(key="VIDAL", folder="af3_vidal_poscontrol", prefix="fold_vidal_cintein123_n16peptide",
         label="VidaL C-intein(123) + N16 peptide CLPKEAVVQIRLTKKG (positive control)", seed="30604",
         chainA="A", nA=123, chainB="B", nB=16, cys_chain="B", cys_res=1,
         his_res=61, asp_res=104, asn_res=123, kind="complex"),
]
RUN_BY_KEY = {r["key"]: r for r in RUNS}
CONTACT_CUTOFF = 4.5
HBOND_CUTOFF = 3.5


# ----------------------------------------------------------------------------- cif / geometry
def parse_cif(path):
    """Minimal mmCIF ATOM-loop parser (label_asym_id / label_seq_id numbering)."""
    cols, rows = [], []
    with open(path) as fh:
        for line in fh:
            if line.startswith("_atom_site."):
                cols.append(line.split(".", 1)[1].strip())
            elif line.startswith("ATOM"):
                rows.append(line.split())
    idx = {c: k for k, c in enumerate(cols)}
    need = ["label_atom_id", "label_comp_id", "label_asym_id", "label_seq_id",
            "Cartn_x", "Cartn_y", "Cartn_z", "B_iso_or_equiv", "group_PDB"]
    for c in need:
        if c not in idx:
            raise KeyError(f"{path}: missing _atom_site.{c}")
    atoms = []
    for p in rows:
        atoms.append(dict(
            atom=p[idx["label_atom_id"]], comp=p[idx["label_comp_id"]],
            chain=p[idx["label_asym_id"]], resseq=int(p[idx["label_seq_id"]]),
            xyz=np.array([float(p[idx["Cartn_x"]]), float(p[idx["Cartn_y"]]), float(p[idx["Cartn_z"]])]),
            b=float(p[idx["B_iso_or_equiv"]])))
    return atoms


def one_atom(atoms, chain, resseq, atom_name):
    for a in atoms:
        if a["chain"] == chain and a["resseq"] == resseq and a["atom"] == atom_name:
            return a["xyz"]
    raise KeyError(f"atom not found: chain {chain} res {resseq} {atom_name}")


def ca_dict(atoms):
    return {(a["chain"], a["resseq"]): a["xyz"] for a in atoms if a["atom"] == "CA"}


def kabsch_transform(P, Q):
    """Return (R, P_centroid, Q_centroid) rotating P onto Q (min RMSD)."""
    Pc = P.mean(0)
    Qc = Q.mean(0)
    H = (P - Pc).T @ (Q - Qc)
    U, _S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1.0, 1.0, d]) @ U.T
    return R, Pc, Qc


def kabsch_rmsd(P, Q):
    R, Pc, Qc = kabsch_transform(P, Q)
    Pr = (P - Pc) @ R.T + Qc
    return float(np.sqrt(np.mean(np.sum((Pr - Q) ** 2, axis=1))))


def dihedral(a, b, c, d):
    b0 = a - b
    b1 = c - b
    b2 = d - c
    b1 = b1 / np.linalg.norm(b1)
    v = b0 - np.dot(b0, b1) * b1
    w = b2 - np.dot(b2, b1) * b1
    return float(np.degrees(np.arctan2(np.dot(np.cross(b1, v), w), np.dot(v, w))))


def peptide_dihedrals(atoms, chain, res_range):
    out = {}
    for i in res_range:
        try:
            phi = dihedral(one_atom(atoms, chain, i - 1, "C"), one_atom(atoms, chain, i, "N"),
                           one_atom(atoms, chain, i, "CA"), one_atom(atoms, chain, i, "C"))
            psi = dihedral(one_atom(atoms, chain, i, "N"), one_atom(atoms, chain, i, "CA"),
                           one_atom(atoms, chain, i, "C"), one_atom(atoms, chain, i + 1, "N"))
            out[i] = (phi, psi)
        except KeyError:
            continue
    return out


# ----------------------------------------------------------------------------- per-model
def analyse_model(run, model_idx, af3_root):
    d = os.path.join(af3_root, run["folder"])
    pref = run["prefix"]
    cf = os.path.join(d, f"{pref}_summary_confidences_{model_idx}.json")
    cif = os.path.join(d, f"{pref}_model_{model_idx}.cif")
    conf = json.load(open(cf))
    atoms = parse_cif(cif)

    model = {
        "run": run["key"], "run_label": run["label"], "seed": run["seed"], "model": model_idx,
        "kind": run["kind"], "n_total_residues": run["nA"] + (run["nB"] if run["chainB"] else 0),
        "peptide_len": run["nB"],
        "iptm": conf.get("iptm"), "ptm": conf.get("ptm"),
        "ranking_score": conf.get("ranking_score"),
        "has_clash": conf.get("has_clash"), "fraction_disordered": conf.get("fraction_disordered"),
        "chain_ptm": conf.get("chain_ptm"), "chain_iptm": conf.get("chain_iptm"),
        "chain_pair_iptm": conf.get("chain_pair_iptm"),
        "chain_pair_pae_min": conf.get("chain_pair_pae_min"),
    }
    pae_mat = conf.get("chain_pair_pae_min")
    if run["kind"] == "complex" and pae_mat is not None and len(pae_mat) == 2:
        model["pae_min_crosschain_A"] = float(min(pae_mat[0][1], pae_mat[1][0]))
        model["pae_min_within_A"] = float(min(pae_mat[0][0], pae_mat[1][1]))
    else:
        model["pae_min_crosschain_A"] = None
        model["pae_min_within_A"] = float(pae_mat[0][0]) if pae_mat else None

    # ---- pLDDT (CA mean)
    ca = ca_dict(atoms)
    chainA_res = [i for i in range(1, run["nA"] + 1)]
    if run["key"] == "FUSED":
        cin_keys = [("A", i) for i in range(13, 143)]
        pep_res = [("A", i) for i in range(1, 13)]
    else:
        cin_keys = [("A", i) for i in chainA_res]
        pep_res = [(run["chainB"], i) for i in range(1, run["nB"] + 1)]
    b_by_res = {}
    for a in atoms:
        if a["atom"] == "CA":
            b_by_res.setdefault((a["chain"], a["resseq"]), a["b"])
    model["peptide_plddt_ca_mean"] = round(float(np.mean([b_by_res[k] for k in pep_res])), 2)
    model["cintein_plddt_ca_mean"] = round(float(np.mean([b_by_res[k] for k in cin_keys])), 2)
    model["all_plddt_ca_mean"] = round(float(np.mean([b_by_res[k] for k in ca])), 2)
    model["peptide_plddt_ca_min"] = round(float(min(b_by_res[k] for k in pep_res)), 2)
    model["peptide_plddt_ca_max"] = round(float(max(b_by_res[k] for k in pep_res)), 2)

    # ---- catalytic geometry
    cys_ch = run["cys_chain"]
    cys_res = run["cys_res"]
    cys_ca = one_atom(atoms, cys_ch, cys_res, "CA")
    cys_sg = one_atom(atoms, cys_ch, cys_res, "SG")
    model["cys_chain_res"] = f"{cys_ch}:{cys_res}"
    model["cys_ca_asp_ca_A"] = round(float(np.linalg.norm(cys_ca - one_atom(atoms, "A", run["asp_res"], "CA"))), 2)
    model["cys_sg_his_nd1_A"] = round(float(np.linalg.norm(cys_sg - one_atom(atoms, "A", run["his_res"], "ND1"))), 2)
    model["cys_ca_asn_ca_A"] = round(float(np.linalg.norm(cys_ca - one_atom(atoms, "A", run["asn_res"], "CA"))), 2)

    # ---- interface (complex runs)
    if run["kind"] == "complex":
        A_atoms = [a for a in atoms if a["chain"] == "A"]
        B_atoms = [a for a in atoms if a["chain"] == "B"]
        Axyz = np.array([a["xyz"] for a in A_atoms])
        Bxyz = np.array([a["xyz"] for a in B_atoms])
        D = np.linalg.norm(Bxyz[:, None, :] - Axyz[None, :, :], axis=2)
        model["min_interchain_heavy_atom_A"] = round(float(D.min()), 2)
        pep_min_per_res = {}
        for a, dd in zip(B_atoms, D.min(axis=1)):
            pep_min_per_res[a["resseq"]] = min(pep_min_per_res.get(a["resseq"], 99.0), float(dd))
        model["peptide_contact_residues_4p5A"] = int(sum(1 for v in pep_min_per_res.values() if v <= CONTACT_CUTOFF))
        cin_min_per_res = {}
        for a, dd in zip(A_atoms, D.min(axis=0)):
            cin_min_per_res[a["resseq"]] = min(cin_min_per_res.get(a["resseq"], 99.0), float(dd))
        cin_contacts = sorted(k for k, v in cin_min_per_res.items() if v <= CONTACT_CUTOFF)
        model["cintein_contact_residues_4p5A"] = len(cin_contacts)
        model["cintein_contact_range_4p5A"] = f"{min(cin_contacts)}-{max(cin_contacts)}" if cin_contacts else None
        pep_NO = [a for a in B_atoms if a["atom"] in ("N", "O")]
        cin_NO = [a for a in A_atoms if a["atom"] in ("N", "O")]
        hb = 0
        for p in pep_NO:
            for q in cin_NO:
                if np.linalg.norm(p["xyz"] - q["xyz"]) <= HBOND_CUTOFF:
                    hb += 1
        model["peptide_backbone_hbonds_3p5A"] = hb
    else:
        model["min_interchain_heavy_atom_A"] = None
        model["peptide_contact_residues_4p5A"] = None
        model["cintein_contact_residues_4p5A"] = None
        model["cintein_contact_range_4p5A"] = None
        model["peptide_backbone_hbonds_3p5A"] = None

    # ---- peptide backbone beta-extended residues
    if run["key"] == "FUSED":
        dih = peptide_dihedrals(atoms, "A", range(2, 12))
        n_int = 10
    else:
        dih = peptide_dihedrals(atoms, "B", range(2, run["nB"]))
        n_int = run["nB"] - 2
    ext = sum(1 for i, (phi, psi) in dih.items() if -160 <= phi <= -50 and 100 <= psi <= 180)
    model["peptide_beta_extended_residues"] = f"{ext}/{n_int}"
    model["peptide_beta_extended_fraction"] = round(ext / n_int, 3)

    return model, atoms, ca


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=DEFAULT_AF3_ROOT,
                    help="folder holding af3_Cintein_N12/ af3_Cintein_scramble12/ af3_fused_142aa/ af3_vidal_poscontrol/")
    ap.add_argument("--outdir", default=os.path.join(PKG, "results"))
    ap.add_argument("--inputs-dir", default=os.path.join(PKG, "inputs"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    os.makedirs(args.outdir, exist_ok=True)

    # ---- verify submitted job requests against inputs/ JSONs
    job_checks = []
    input_by_seed = {}
    for f in sorted(glob.glob(os.path.join(args.inputs_dir, "af3_*.json"))):
        arr = json.load(open(f))
        for job in arr:
            input_by_seed[job["modelSeeds"][0]] = (os.path.basename(f), job)
    for run in RUNS:
        jr = json.load(open(os.path.join(af3_root, run["folder"], run["prefix"] + "_job_request.json")))[0]
        in_name, in_job = input_by_seed[run["seed"]]
        seqs_jr = [s["proteinChain"]["sequence"] for s in jr["sequences"]]
        seqs_in = [s["proteinChain"]["sequence"] for s in in_job["sequences"]]
        ok = (str(jr["modelSeeds"][0]) == run["seed"] and jr["name"] == in_job["name"] and seqs_jr == seqs_in)
        job_checks.append(dict(run=run["key"], seed=run["seed"], job_name=jr["name"], input_file=in_name,
                               match=bool(ok), chain_lengths=[len(s) for s in seqs_jr]))
        if not ok:
            raise SystemExit(f"job_request mismatch for {run['key']}")

    models = []
    atoms_by = {}
    ca_by = {}
    for run in RUNS:
        for i in range(5):
            m, atoms, ca = analyse_model(run, i, af3_root)
            models.append(m)
            atoms_by[(run["key"], i)] = atoms
            ca_by[(run["key"], i)] = ca

    # ---- Kabsch RMSD matrices
    def ca_array(key, i, order):
        ca = ca_by[(key, i)]
        return np.array([ca[k] for k in order])

    # within-run ordering
    within_orders = {
        "N12": [("B", r) for r in range(1, 13)] + [("A", r) for r in range(1, 131)],
        "SCR": [("B", r) for r in range(1, 13)] + [("A", r) for r in range(1, 131)],
        "FUSED": [("A", r) for r in range(1, 143)],
        "VIDAL": [("A", r) for r in range(1, 124)] + [("B", r) for r in range(1, 17)],
    }
    within = {}
    for k, order in within_orders.items():
        M = np.zeros((5, 5))
        for i in range(5):
            for j in range(5):
                M[i, j] = kabsch_rmsd(ca_array(k, i, order), ca_array(k, j, order))
        within[k] = M
        for i in range(5):
            for m in models:
                if m["run"] == k and m["model"] == i:
                    m["rmsd_to_run_m0_A"] = round(float(M[i, 0]), 3)

    # N12 (split) vs FUSED: fused order (A,1..142); N12 order B1..12 + A1..130
    n12_vs_fused = np.zeros((5, 5))
    n12_vs_fused_cin = np.zeros((5, 5))
    n12_vs_fused_pep = np.zeros((5, 5))
    fused_order = [("A", r) for r in range(1, 143)]
    split_order = [("B", r) for r in range(1, 13)] + [("A", r) for r in range(1, 131)]
    for i in range(5):
        P = ca_array("N12", i, split_order)
        for j in range(5):
            Q = ca_array("FUSED", j, fused_order)
            n12_vs_fused[i, j] = kabsch_rmsd(P, Q)
            n12_vs_fused_cin[i, j] = kabsch_rmsd(P[12:], Q[12:])
            n12_vs_fused_pep[i, j] = kabsch_rmsd(P[:12], Q[:12])
    for m in models:
        if m["run"] == "N12":
            m["rmsd_to_fused_m0_142CA_A"] = round(float(n12_vs_fused[m["model"], 0]), 3)
        elif m["run"] == "FUSED":
            m["rmsd_to_fused_m0_142CA_A"] = round(float(n12_vs_fused[0, m["model"]]), 3)
        else:
            m["rmsd_to_fused_m0_142CA_A"] = None

    # per-residue C-alpha deviation: N12 m0 vs FUSED m0 after 142-CA fit, for all 25 pairs
    per_res_50 = np.zeros((5, 5, 142))
    for i in range(5):
        P = ca_array("N12", i, split_order)
        for j in range(5):
            Q = ca_array("FUSED", j, fused_order)
            R, Pc, Qc = kabsch_transform(P, Q)
            Pr = (P - Pc) @ R.T + Qc
            per_res_50[i, j] = np.sqrt(np.sum((Pr - Q) ** 2, axis=1))
    dev_m0 = per_res_50[0, 0]
    per_residue_dev = []
    seq_fused = ("CLTPDTKVEILV" + "MQTKVIEIKDIKVGDMIKSYEDNKVVYKRVTNVWDTVVEHDQQIELVFTNGTTLSCSTDHPIMCLIGDTIAEKLPLELSTYDMVLCDSGITFLDEVKRPTNPIGYIDIEVEDTHVFYAATSGTDMVLTHN")
    for r in range(1, 143):
        per_residue_dev.append(dict(
            fused_res=r, resname=seq_fused[r - 1],
            region=("N12 (1-12)" if r <= 12 else "C-intein (13-142)"),
            dev_m0_m0_A=round(float(dev_m0[r - 1]), 3),
            dev_25pair_mean_A=round(float(per_res_50[:, :, r - 1].mean()), 3),
            dev_25pair_max_A=round(float(per_res_50[:, :, r - 1].max()), 3)))
    dev_summary = {
        "m0_m0_mean_A": round(float(dev_m0.mean()), 3),
        "m0_m0_max_A": round(float(dev_m0.max()), 3),
        "m0_m0_argmax_fused_res": int(dev_m0.argmax()) + 1,
        "m0_m0_N12_mean_A": round(float(dev_m0[:12].mean()), 3),
        "m0_m0_Cintein_mean_A": round(float(dev_m0[12:].mean()), 3),
        "m0_m0_rmsd_excl_fused_res13_A": round(float(np.sqrt(np.mean(np.delete(dev_m0, 12) ** 2))), 3),
        "m0_m0_rmsd_excl_fused_res11_15_A": round(float(np.sqrt(np.mean(np.delete(dev_m0, np.arange(10, 15)) ** 2))), 3),
        "25pair_mean_A": round(float(per_res_50.mean()), 3),
        "25pair_max_A": round(float(per_res_50.max()), 3),
    }
    # top deviating residues (m0-m0)
    top = sorted([(float(dev_m0[r]), r + 1) for r in range(142)], reverse=True)[:10]
    dev_summary["m0_m0_top10"] = [dict(fused_res=r, dev_A=round(d, 3)) for d, r in top]

    # ---- write CSV / JSON
    cols = ["run", "seed", "model", "iptm", "ptm", "pae_min_crosschain_A", "peptide_plddt_ca_mean",
            "cintein_plddt_ca_mean", "all_plddt_ca_mean", "cys_chain_res", "cys_ca_asp_ca_A",
            "cys_sg_his_nd1_A", "cys_ca_asn_ca_A", "min_interchain_heavy_atom_A",
            "peptide_contact_residues_4p5A", "peptide_backbone_hbonds_3p5A",
            "peptide_beta_extended_residues", "rmsd_to_run_m0_A", "rmsd_to_fused_m0_142CA_A",
            "ranking_score", "has_clash", "fraction_disordered"]
    csv_path = os.path.join(args.outdir, "af3_20model_table.csv")
    with open(csv_path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(cols)
        for m in models:
            w.writerow(["" if m.get(c) is None else m.get(c) for c in cols])

    json_path = os.path.join(args.outdir, "af3_20model_table.json")
    json.dump(dict(af3_root=af3_root, job_checks=job_checks, models=models,
                   kabsch=dict(within_run_CA_RMSD={k: np.round(v, 3).tolist() for k, v in within.items()},
                               N12_vs_FUSED_142CA_RMSD=np.round(n12_vs_fused, 3).tolist(),
                               N12_vs_FUSED_Cintein130_RMSD=np.round(n12_vs_fused_cin, 3).tolist(),
                               N12_vs_FUSED_N12peptide12_RMSD=np.round(n12_vs_fused_pep, 3).tolist()),
                   per_residue_deviation_N12_vs_FUSED=per_residue_dev,
                   per_residue_deviation_summary=dev_summary),
              open(json_path, "w"), indent=1, ensure_ascii=False)

    # ---- per-run summary
    def rng(vals):
        vals = [v for v in vals if v is not None]
        if not vals:
            return None
        return dict(min=float(min(vals)), max=float(max(vals)), mean=round(float(np.mean(vals)), 4),
                    median=float(np.median(vals)), n=len(vals))

    metrics = ["iptm", "ptm", "pae_min_crosschain_A", "peptide_plddt_ca_mean", "cintein_plddt_ca_mean",
               "all_plddt_ca_mean", "cys_ca_asp_ca_A", "cys_sg_his_nd1_A", "cys_ca_asn_ca_A",
               "min_interchain_heavy_atom_A", "peptide_contact_residues_4p5A",
               "peptide_backbone_hbonds_3p5A", "rmsd_to_run_m0_A", "ranking_score"]
    summary = dict(n_models=len(models), runs={})
    for run in RUNS:
        k = run["key"]
        ms = [m for m in models if m["run"] == k]
        entry = {mm: rng([m[mm] for m in ms]) for mm in metrics}
        entry["label"] = run["label"]
        entry["seed"] = run["seed"]
        entry["beta_extended"] = [m["peptide_beta_extended_residues"] for m in ms]
        summary["runs"][k] = entry

    # paired deltas N12 vs SCR and N12 vs VIDAL, N12 vs FUSED (per model index)
    def paired(a, b, mm):
        va = [m[mm] for m in models if m["run"] == a]
        vb = [m[mm] for m in models if m["run"] == b]
        d = [round(x - y, 4) for x, y in zip(va, vb) if x is not None and y is not None]
        return dict(a_plus_b_minus=d, mean_delta=round(float(np.mean(d)), 4) if d else None,
                    all_greater=all(x > 0 for x in d), all_less=all(x < 0 for x in d)) if d else None

    summary["paired_deltas"] = {}
    for b in ["SCR", "VIDAL", "FUSED"]:
        summary["paired_deltas"][f"N12_vs_{b}"] = {
            mm: paired("N12", b, mm) for mm in
            ["iptm", "ptm", "pae_min_crosschain_A", "peptide_plddt_ca_mean", "cintein_plddt_ca_mean",
             "cys_ca_asp_ca_A", "cys_sg_his_nd1_A", "cys_ca_asn_ca_A", "peptide_backbone_hbonds_3p5A"]}

    summary["kabsch_summary"] = {
        "within_run_5x5_range_A": {k: [round(float(v[~np.eye(5, dtype=bool)].min()), 3),
                                       round(float(v[~np.eye(5, dtype=bool)].max()), 3)] for k, v in within.items()},
        "N12_vs_FUSED_142CA_range_A": [round(float(n12_vs_fused.min()), 3), round(float(n12_vs_fused.max()), 3)],
        "N12_vs_FUSED_142CA_m0_m0_A": round(float(n12_vs_fused[0, 0]), 3),
        "N12_vs_FUSED_Cintein130_range_A": [round(float(n12_vs_fused_cin.min()), 3), round(float(n12_vs_fused_cin.max()), 3)],
        "N12_vs_FUSED_N12peptide12_range_A": [round(float(n12_vs_fused_pep.min()), 3), round(float(n12_vs_fused_pep.max()), 3)],
        "per_residue_deviation_summary": dev_summary,
    }

    # catalytic-distance collapse (SCR - N12)
    scr_n12 = {}
    for mm in ["cys_ca_asp_ca_A", "cys_sg_his_nd1_A", "cys_ca_asn_ca_A"]:
        a = [m[mm] for m in models if m["run"] == "SCR"]
        b = [m[mm] for m in models if m["run"] == "N12"]
        scr_n12[mm] = dict(scr_minus_n12_min=round(float(min(a) - max(b)), 2),
                           scr_minus_n12_max=round(float(max(a) - min(b)), 2),
                           delta_per_model=[round(x - y, 2) for x, y in zip(a, b)])
    summary["catalytic_collapse_SCR_minus_N12"] = scr_n12

    sum_path = os.path.join(args.outdir, "af3_summary.json")
    json.dump(summary, open(sum_path, "w"), indent=1, ensure_ascii=False)

    # ---- verified_numbers.json — flat list of headline numbers (+ sha256 of the two result tables)
    def sha256(path):
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            h.update(fh.read())
        return h.hexdigest()

    verified = dict(
        n_models=len(models),
        runs={k: {"ipTM": [summary["runs"][k]["iptm"]["min"], summary["runs"][k]["iptm"]["max"]] if summary["runs"][k]["iptm"] else None,
                  "pTM": [summary["runs"][k]["ptm"]["min"], summary["runs"][k]["ptm"]["max"]],
                  "pae_min_crosschain_A": [summary["runs"][k]["pae_min_crosschain_A"]["min"], summary["runs"][k]["pae_min_crosschain_A"]["max"]] if summary["runs"][k]["pae_min_crosschain_A"] else None,
                  "peptide_plddt_ca": [summary["runs"][k]["peptide_plddt_ca_mean"]["min"], summary["runs"][k]["peptide_plddt_ca_mean"]["max"]],
                  "all_plddt_ca": [summary["runs"][k]["all_plddt_ca_mean"]["min"], summary["runs"][k]["all_plddt_ca_mean"]["max"]],
                  "cys_ca_asp_ca_A": [summary["runs"][k]["cys_ca_asp_ca_A"]["min"], summary["runs"][k]["cys_ca_asp_ca_A"]["max"]],
                  "cys_sg_his_nd1_A": [summary["runs"][k]["cys_sg_his_nd1_A"]["min"], summary["runs"][k]["cys_sg_his_nd1_A"]["max"]],
                  "cys_ca_asn_ca_A": [summary["runs"][k]["cys_ca_asn_ca_A"]["min"], summary["runs"][k]["cys_ca_asn_ca_A"]["max"]]}
               for k in ["N12", "SCR", "FUSED", "VIDAL"]},
        kabsch=summary["kabsch_summary"],
        catalytic_collapse_SCR_minus_N12=scr_n12,
        sha256=dict(af3_20model_table_csv=sha256(csv_path), af3_20model_table_json=sha256(json_path)),
        job_checks=job_checks,
    )
    json.dump(verified, open(os.path.join(args.outdir, "verified_numbers.json"), "w"), indent=1, ensure_ascii=False)

    # ---- console summary
    print("wrote", csv_path, json_path, sum_path)
    for k in ["N12", "SCR", "FUSED", "VIDAL"]:
        s = summary["runs"][k]
        def f(mm):
            v = s[mm]
            return "NA" if v is None else f"{v['min']}–{v['max']}"
        print(f"{k:5s} ipTM {f('iptm'):12s} pTM {f('ptm'):10s} PAEm {f('pae_min_crosschain_A'):12s} "
              f"pep_pLDDT {f('peptide_plddt_ca_mean'):12s} CA-Asp {f('cys_ca_asp_ca_A'):12s} "
              f"SG-His {f('cys_sg_his_nd1_A'):12s} CA-Asn {f('cys_ca_asn_ca_A'):12s} beta {s['beta_extended']}")
    print("N12 vs FUSED 142CA m0-m0 =", summary["kabsch_summary"]["N12_vs_FUSED_142CA_m0_m0_A"],
          "| range", summary["kabsch_summary"]["N12_vs_FUSED_142CA_range_A"])
    print("per-res m0-m0 mean/max =", dev_summary["m0_m0_mean_A"], dev_summary["m0_m0_max_A"], "argmax", dev_summary["m0_m0_argmax_fused_res"])


if __name__ == "__main__":
    main()
