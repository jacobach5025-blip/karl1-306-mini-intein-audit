#!/usr/bin/env python3
"""00_verify_phase1_locus.py — Phase 1 locus arithmetic re-verification for
Claude Conjecture #306 (KARL-1 NrdA 12-aa N-intein), from the GenBank records.

Reads (not redistributed in this package; local research/intein-306/data/):
  data/NC_049441.gb                 — RefSeq Acinetobacter phage KARL-1 (166,560 bp)
  data/phage_survey/gb_*.gb         — 73 Acinetobacter phage genomes >= 120 kb
Writes:
  results/phase1_locus_verification.json

Checks:
  * CDS coordinates of YP_009881478.1 (frag1), YP_009881480.1 (frag2),
    YP_009881479.1 (gap ORF, DUF7487)
  * N-intein = frag1 translation residues 287-298 = CLTPDTKVEILV; codon 287 = TGC
  * C-intein = frag2 translation residues 1-130 ends H129-N130; +1 codon 43119-43121 = TGT
  * insertion 41,811-43,118 = 1,308 nt = 36 + 3 + 879 + 390 = 436 codons
  * virtual spliced product = frag1[1-286] + frag2[131-647] = 803 aa
  * global alignment (BLOSUM62) of the 803-aa virtual product vs intact homolog
    UYL85993.1 (OP585103) -> identical residues / 803, indels
  * best local BLOSUM62 alignment of N12 against the 803-aa intact homolog
"""
from __future__ import annotations

import glob
import json
import os

import numpy as np
from Bio import SeqIO, Align
from Bio.Align import substitution_matrices

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
DEFAULT_DATA = os.path.join(ROOT, "research", "intein-306", "data")
OUT = os.path.join(PKG, "results", "phase1_locus_verification.json")


def find_cds(rec, protein_id):
    for f in rec.features:
        if f.type == "CDS" and protein_id in f.qualifiers.get("protein_id", []):
            return f
    raise KeyError(protein_id)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=DEFAULT_DATA)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    rec = SeqIO.read(os.path.join(args.data, "NC_049441.gb"), "genbank")
    seq = str(rec.seq).upper()
    genome_len = len(seq)
    cds_all = [f for f in rec.features if f.type == "CDS"]
    f1 = find_cds(rec, "YP_009881478.1")
    f2 = find_cds(rec, "YP_009881480.1")
    fgap = find_cds(rec, "YP_009881479.1")

    def coord(f):
        s, e = int(f.location.start) + 1, int(f.location.end)  # 1-based inclusive
        return s, e, e - s + 1, (e - s + 1) // 3 - 1, str(f.qualifiers["translation"][0])

    f1s, f1e, f1len, f1aa, f1tr = coord(f1)
    f2s, f2e, f2len, f2aa, f2tr = coord(f2)
    fs, fe, flen, faa, ftr = coord(fgap)

    n12_start, n12_end = f1e - 36 - 3 + 1, f1e - 3  # last 36 nt before stop = 41,811..41,846
    # make explicit from coordinates: stop codon is the last 3 nt of frag1
    stop1 = seq[f1e - 3:f1e]
    n12_start = f1e - 3 - 36 + 1
    n12_end = f1e - 3
    n12_nt = seq[n12_start - 1:n12_end]
    n12_aa = f1tr[-12:]
    cys1_codon = seq[n12_start - 1:n12_start + 2]
    plus1_start = f2s + 390  # first codon after the 130-codon C-intein
    plus1_codon = seq[plus1_start - 1:plus1_start + 2]
    plus1_aa = f2tr[130]
    c_intein = f2tr[:130]
    gap_start, gap_end = f1e + 1, f2s - 1
    insert_start, insert_end = n12_start, plus1_start - 1
    insert_len = insert_end - insert_start + 1
    gap_len = gap_end - gap_start + 1

    spliced = f1tr[:286] + f2tr[130:]
    # intact homolog
    intact = None
    for fn in sorted(glob.glob(os.path.join(args.data, "phage_survey", "gb_*.gb"))):
        for r in SeqIO.parse(fn, "genbank"):
            for f in r.features:
                if f.type == "CDS" and "UYL85993.1" in f.qualifiers.get("protein_id", []):
                    intact = str(f.qualifiers["translation"][0])
                    break
            if intact:
                break
        if intact:
            break
    if intact is None:
        raise SystemExit("intact homolog UYL85993.1 not found in phage_survey gb_*.gb")

    blosum = substitution_matrices.load("BLOSUM62")
    aligner = Align.PairwiseAligner()
    aligner.mode = "global"
    aligner.substitution_matrix = blosum
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    aligner.end_gap_score = 0

    aln = aligner.align(spliced, intact)[0]
    # count identities from the alignment string
    s_aln, t_aln = aln[0], aln[1]
    ident = sum(1 for a, b in zip(s_aln, t_aln) if a == b and a != "-")
    gaps = s_aln.count("-") + t_aln.count("-")

    # best local alignment of N12 against intact
    loc = Align.PairwiseAligner()
    loc.mode = "local"
    loc.substitution_matrix = blosum
    loc.open_gap_score = -11
    loc.extend_gap_score = -1
    best = loc.score(n12_aa, intact)

    out = dict(
        genome=dict(accession=rec.id, length_bp=genome_len, n_CDS=len(cds_all)),
        frag1=dict(protein_id="YP_009881478.1", start=f1s, end=f1e, nt=f1len, aa=f1aa),
        frag2=dict(protein_id="YP_009881480.1", start=f2s, end=f2e, nt=f2len, aa=f2aa),
        gap_ORF=dict(protein_id="YP_009881479.1", start=fs, end=fe, nt=flen, aa=faa),
        n_intein=dict(start=n12_start, end=n12_end, nt=len(n12_nt), aa=n12_aa,
                      cys1_codon=cys1_codon, starts_C=n12_aa.startswith("C"), length=len(n12_aa)),
        stop_codon_frag1=dict(start=f1e - 2, end=f1e, codon=stop1),
        gap=dict(start=gap_start, end=gap_end, nt=gap_len),
        c_intein=dict(start=f2s, end=f2s + 390 - 1, nt=390, length=len(c_intein),
                      ends_HN=c_intein.endswith("HN")),
        plus1=dict(start=plus1_start, end=plus1_start + 2, codon=plus1_codon, residue=plus1_aa),
        insertion=dict(start=insert_start, end=insert_end, nt=insert_len,
                       arithmetic=f"{len(n12_nt)}+3+{gap_len}+390", codons=insert_len // 3,
                       in_frame=(insert_len % 3 == 0)),
        spliced_product=dict(length=len(spliced),
                             intact_homolog="UYL85993.1 (OP585103)",
                             alignment_identity=ident, aligned_total=len(spliced),
                             identity_pct=round(100.0 * ident / len(spliced), 2),
                             gap_positions=gaps,
                             n12_best_local_blosum62_score=float(best)),
    )
    # assertions = the numbers quoted in the manuscript
    assert f1s == 40953 and f1e == 41849 and f1aa == 298
    assert f2s == 42729 and f2e == 44672 and f2aa == 647
    assert n12_start == 41811 and n12_end == 41846 and n12_aa == "CLTPDTKVEILV"
    assert cys1_codon == "TGC" and stop1 == "TAA"
    assert gap_start == 41850 and gap_end == 42728 and gap_len == 879
    assert plus1_start == 43119 and plus1_codon == "TGT" and plus1_aa == "C"
    assert insert_start == 41811 and insert_end == 43118 and insert_len == 1308
    assert len(spliced) == 803 and len(intact) == 803 and ident == 796 and gaps == 0
    assert len(cds_all) == 253

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    json.dump(out, open(args.out, "w"), indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
