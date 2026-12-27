# #306 KARL-1 — independent computational preprint package: a four-run, 20-model AlphaFold Server benchmark of a 12-residue N-intein docked to the 130-residue C-intein, plus a 73-genome Acinetobacter phage RNR insertion-site survey (public preprint; Zenodo Version DOI 10.5281/zenodo.25675977; Concept DOI 10.5281/zenodo.25675976)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25675977-brightgreen.svg)](https://doi.org/10.5281/zenodo.25675977)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25675976-blue.svg)](https://doi.org/10.5281/zenodo.25675976)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-27 13:32 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25675977](https://doi.org/10.5281/zenodo.25675977)** · **Concept DOI: [10.5281/zenodo.25675976](https://doi.org/10.5281/zenodo.25675976)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/karl1-306-mini-intein-audit](https://github.com/jacobach5025-blip/karl1-306-mini-intein-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/karl1-306-mini-intein-audit/releases/tag/v1.0.0) · Zenodo record [25675977](https://zenodo.org/records/25675977) (v1.0.0)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. What this package is (and is not)

An independent computational audit of **Claude Conjecture #306** (*Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues*, Version 1, 2026-12-17, <https://conjectures.claude.com/genome-gazing/306>).

It combines:

1. **Phase 1 re-verification** — exact locus arithmetic of the KARL-1 NrdA insertion (`NC_049441.1` / `MH713599.1`), domain/catalytic content of the 130-aa C-intein (precomputed InterPro; gp41-1 PDB 6QAZ alignment), and a survey of **73 complete *Acinetobacter* phage genomes ≥120 kb**.
2. **Phase 2 AF3 benchmark** — **four AlphaFold Server jobs × 5 models = 20 models** (seeds 30601–30604): **N12** test (C-intein 130 + N12 peptide `CLTPDTKVEILV`), **SCR** composition-matched scramble negative control (`LLTCVTVIDPEK`), **FUSED** N12+C130 142-aa single-chain reference, and **VIDAL** VidaL C123 + N16 positive control (`CLPKEAVVQIRLTKKG`). All metrics and Kabsch Cα RMSDs were recomputed directly from the raw AF3 output in Python.
3. **Scoped prior-audit ledger** — searches of Zenodo, GitHub, Europe PMC, PostPrint and cached general web on 2026-12-27.

**Scoped prior-audit statement:** no prior independent audit of #306 was found in the searched public indexes (**0 teams**); the only related record is Sohail's Zenodo triage (`10.5281/zenodo.25577643`), which explicitly is *"not evidence for or against any conjecture"*. X was not searched **[미확인]**. This is **not a priority claim**.

**It does NOT claim** that the 12-aa N-intein splices, binds or catalyses anything; that AF3 confidence alone is sequence-specific evidence; that the conjecture's 195-group / dN/dS / raw-read statistics were reproduced; or that any structure was directly compared to the 6VGV crystal coordinates (no 6VGV-coordinate RMSD was computed — the VidaL comparison is AF3-predicted vs AF3-predicted, and the VidaL job's peptide chain was templated on 6VGV). See `NOTICE.md` §5 and `MANUSCRIPT.md` §5.

---

## 2. Headline results (all recomputed by `scripts/01_analyze_af3_20models.py` + `scripts/phase1/analyze_survey.py`)

### 2.1 Phase 1 — locus and 73-genome survey (Figure 2)

- **Insertion arithmetic — error 0.** `NC_049441.1` 41,811–43,118 = **1,308 nt = 36 (N12) + 3 (stop) + 879 (gap) + 390 (C-intein) = 436 codons**, in-frame before NrdA codon 287. N-intein `CLTPDTKVEILV` (Cys1 = TGC 41,811–41,813); C-intein 130 aa (42,729–43,118; M1…H129-N130); **+1 Cys131** (TGT 43,119–43,121). Gap ORF `YP_009881479.1` = 299 aa DUF7487 (PF24308), not a nuclease.
- **Virtual spliced product** 803 aa = 286 + 517 aa; **796/803 = 99.1 %** identical to intact homolog `UYL85993.1` (OP585103), 0 indels. N12 has no homolog inside that 803-aa protein (best local BLOSUM62 score 17).
- **73 *Acinetobacter* phage genomes (≥120 kb, deduplicated):** **60/73** carry the insertion-site motif `…CSQGGIRK…`; **+1 residue = Cys in 60/60** (7 context variants); 59 intact NrdA (56×803, 2×804, 1×750 aa); **the only split NrdA is KARL-1 (1/73)**; 13 no motif.
- **C-intein is a canonical HINT fold:** InterPro Hint `cd00081` (4–130), intein C-terminal splicing region `IPR030934` (107–131); gp41-1 (PDB 6QAZ) alignment 115 columns, 33.0 % identity, catalytic residues 1:1 — His63→His60, Asp107→Asp107, Thr123→Thr128, His124→His129, Asn125→Asn130.
- **Caveat:** the 73 cultured phage genomes are not the conjecture's 195-group metagenomic set; the four SRA relative assemblies were not checked **[미확인]**.

### 2.2 AF3 four-run, 20-model benchmark (Figures 1 and 3; Table A1)

| Run (5 models each) | Seed | ipTM | Cross-chain PAE min (Å) | Peptide pLDDT (Cα) | Cys Cα–Asp Cα (Å) | Cys Sγ–His ND1 (Å) | Cys Cα–Asn Cα (Å) | Peptide contacts / H-bonds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **N12 test** — C-intein(130) + N12 | 30601 | **0.94–0.95** | **0.80** (all 5) | **98.70–98.74** | **4.65–4.76** | **6.02–6.15** | **7.78–7.82** | 12/12 · 17–18 |
| **FUSED** — N12+C130 142 aa | 30603 | — (monomer; pTM 0.92–0.93) | — (within-chain 0.76) | 96.26–96.48 (res 1–12); all 97.20–97.29 | 4.59–4.84 | 5.61–5.88 | 7.45–7.81 | — |
| **VIDAL positive control** — C123 + N16 | 30604 | 0.93 | 0.79–0.80 | 97.19–97.24 | 4.75–4.94 | 5.97–6.26 | 6.78–7.32 | 15/15 · 22–23 |
| **SCR negative control** — C130 + scramble12 | 30602 | **0.74–0.77** | 1.69–2.21 | 80.59–84.20 | **11.93–12.12** | **15.07–15.16** | **13.70–14.30** | 10–11/12 · 15–16 |

- **N12 test:** all 12 peptide residues contact the C-intein (≤4.5 Å; 33 C-intein residues; min heavy-atom distance 2.57–2.64 Å), 17–18 backbone N/O pairs ≤3.5 Å, 8/10 interior residues β-extended; pTM 0.92–0.93, C-intein pLDDT 98.40–98.46, has_clash 0.0 in all 20 models.
- **Split vs fused:** all 25 N12×FUSED model pairs superpose to **0.577–0.638 Å over 142 matched Cα** (m0–m0 **0.620 Å**; C-intein 130 Cα 0.582–0.646; N12 12 Cα 0.335–0.430). Per-residue deviation: mean 0.313 Å, max **6.20 Å at fused res 13 (C-intein Met1, the junction)**; excluding res 13 **0.340 Å** (0.297 Å excluding res 11–15).
- **Scramble caveat (critical self-falsification):** the composition-matched scramble also docks onto the same β-sheet edge with ipTM 0.74–0.77, pTM 0.87–0.89, peptide pLDDT 80.59–84.20, 10–11 peptide contacts, 15–16 backbone H-bonds. AF3 fills this empty HINT β-sheet with a 12-mer regardless of sequence. **Only the catalytic geometry separates them: a collapse of 6–9 Å (paired Δ: Cα–Asp −7.33, Sγ–His −9.02, Cα–Asn −6.17 Å; 5/5 models).** N12 − SCR ipTM +0.184 (5/5), PAE min −1.14 Å (5/5), peptide pLDDT +16.2 (5/5).
- **Not proven:** in vitro splicing activity is **untested**; 5 models per job share one seed (not independent biological replicates); AF3 is a structural-compatibility prediction, not catalysis/binding evidence; no direct 6VGV-coordinate RMSD was computed.

**Figure 1** — `figures/fig1_af3_4run_20model_benchmark.png` (3780 × 2460 px, 300 dpi): (A) ipTM, (B) peptide pLDDT, (C) cross-chain PAE minimum, (D–F) the three catalytic distances.
**Figure 2** — `figures/fig2_karl1_locus_and_phage_survey.png` (3960 × 2670 px, 300 dpi): (A) 1,308-nt locus schematic and 803-aa spliced product, (B) 73-genome survey waffle, (C) +1 context sequence alignment (+1 Cys 60/60).
**Figure 3** — `figures/fig3_catalytic_triad_geometry_and_rmsd.png` (3840 × 2520 px, 300 dpi): (A) Cys1–Asp–His–Asn distance distributions, (B) split-vs-fused per-residue Cα deviation, (C) 5×5 N12×FUSED Cα RMSD matrix.

---

## 3. Package map

| Path | Content |
| --- | --- |
| `MANUSCRIPT.md` | Full English manuscript (abstract, methods, results, limitations, references, Appendix A per-model table, Appendix B verdict table) |
| `MANUSCRIPT_KO.pdf` | Korean manuscript PDF (ReportLab, Noto Sans/Serif KR; cover, document information table, version history, header/footer with `업데이트` stamp, all three figures and tables) |
| `README.md` | This file |
| `CITATION.cff` | Citation metadata (author: Gilboda (@gilboda1), Ph.D.; ORCID 0009-0007-7658-6561; v1.0.0 Version DOI 10.5281/zenodo.25675977; Concept DOI 10.5281/zenodo.25675976) |
| `NOTICE.md` | Attribution, AI-collaboration notice, prior-work respect, AF3 terms, what the package does NOT claim |
| `LICENSE`, `LICENSE-DATA` | MIT (code) · CC BY 4.0 (text, tables, figures) |
| `terms_of_use.md` | AlphaFold Server Output Terms of Use (verbatim copy) |
| `inputs/` | 4 AF3 job-request JSONs, `KARL1_intein306_sequences_verified.fasta`, `KARL1_intein306_sequence_metadata.json`, `README_inputs.md`, `README_inputs_phase1_original.md` |
| `scripts/00_verify_phase1_locus.py` | Re-verifies the Phase 1 locus arithmetic from `NC_049441.gb` + `phage_survey/gb_*.gb` (coordinates, codons, 1,308 nt, 803-aa spliced product 796/803, N12 BLOSUM62 score) → `results/phase1_locus_verification.json` |
| `scripts/01_analyze_af3_20models.py` | Recomputes all 20-model metrics, 5×5 Kabsch matrices, per-residue deviation → `results/` |
| `scripts/02_make_fig1_af3_benchmark.py` | Figure 1 |
| `scripts/03_make_fig2_locus_and_survey.py` | Figure 2 |
| `scripts/04_make_fig3_catalytic_geometry_rmsd.py` | Figure 3 |
| `scripts/05_build_ko_pdf.py` | Builds `MANUSCRIPT_KO.pdf` (needs Noto KR fonts in `reports/assets/fonts/`) |
| `scripts/phase1/` | Phase 1 working scripts (as used in `research/intein-306/scripts/`): `analyze_survey.py`, `make_inputs.py`, `survey_acinetobacter_phages.py` |
| `scripts/README.md` | Script execution notes |
| `results/af3_20model_table.csv` / `.json` | 20-model table + Kabsch matrices + per-residue deviation |
| `results/af3_summary.json` | Per-run ranges, paired deltas, catalytic collapse, Kabsch summary |
| `results/verified_numbers.json` | Headline numbers, SHA-256 of tables, job-request checks |
| `results/phase1_survey_summary.json` | 73-genome survey counts and +1 contexts |
| `results/phase1_locus_verification.json` | Phase 1 locus arithmetic checks (1,308 nt, codons TGC/TGT, 803-aa spliced product 796/803 = 99.13 %, N12 BLOSUM62 score 17) |
| `figures/` | `fig1…`, `fig2…`, `fig3…` each as `.png` (300 dpi) and `.pdf` |

Raw AF3 outputs are **not** in this package (AlphaFold Server Output Terms of Use). The analysis script defaults to `../../../research/intein-306` (`--af3-root` to override).

---

## 4. Reproduction

```bash
cd publish/karl1-306-mini-intein-audit
python3 scripts/00_verify_phase1_locus.py
python3 scripts/01_analyze_af3_20models.py
python3 scripts/02_make_fig1_af3_benchmark.py
python3 scripts/03_make_fig2_locus_and_survey.py
python3 scripts/04_make_fig3_catalytic_geometry_rmsd.py
python3 scripts/05_build_ko_pdf.py
```

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `biopython>=1.80`, `reportlab>=4.0`, `pymupdf>=1.24` (see `requirements.txt`).

---

## 5. Limitations in one paragraph

The 12-aa N-intein hypothesis passes a **structural-plausibility** check (AF3 places N12 as an extra β-strand of the HINT fold, 0.620 Å from the fused 142-aa reference; Cys1 geometry 4.65–6.15 / 7.78–7.82 Å). It does not pass as a proof: (1) the composition-matched scramble also docks the same β-sheet edge with ipTM 0.74–0.77 — only catalytic geometry separates it (6–9 Å collapse); (2) **in vitro splicing is untested**; (3) five models = one seed, not independent replicates; (4) the conjecture's 195-group / dN/dS / raw-read evidence is **[미확인]**; (5) "0 prior audits" holds only for the searched public indexes (X not searched); (6) no direct 6VGV experimental-coordinate overlay was computed, and the VidaL control was templated on 6VGV while N12 had no intein template — controls are not symmetric.
