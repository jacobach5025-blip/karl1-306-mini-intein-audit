# scripts/ — execution notes

**업데이트: 2026-12-27 13:20 KST** · Version 1.0.0

## Phase 1 verification (this paper, §3.1–§3.2)

| Script | Reads | Writes (`results/`) |
| --- | --- | --- |
| `00_verify_phase1_locus.py` | `research/intein-306/data/NC_049441.gb` + `data/phage_survey/gb_*.gb` (not redistributed) | `phase1_locus_verification.json` — asserts frag1 40,953–41,849 (298 aa), frag2 42,729–44,672 (647 aa), N12 41,811–41,846 `CLTPDTKVEILV` (TGC), stop TAA, gap 41,850–42,728 (879 nt), C-intein 130 aa ends HN, +1 43,119–43,121 TGT=Cys, insertion 41,811–43,118 = 1,308 nt = 36+3+879+390 (436 codons), virtual spliced product 803 aa vs UYL85993.1 (OP585103) = 796/803 (99.13 %), 0 gaps, N12 best local BLOSUM62 score 17, 253 CDS |

## AF3 benchmark (this paper, §3.4–§3.5)

| Script | Reads | Writes (`results/`) |
| --- | --- | --- |
| `01_analyze_af3_20models.py` | The four AF3 output folders (`af3_Cintein_N12`, `af3_Cintein_scramble12`, `af3_fused_142aa`, `af3_vidal_poscontrol`): `summary_confidences_*.json`, `model_*.cif`, `*_job_request.json`; and `inputs/af3_*.json`. Default root: `../../../research/intein-306` (override `--af3-root`). | `af3_20model_table.csv`, `af3_20model_table.json` (20 rows + 5×5 Kabsch matrices + per-residue deviation), `af3_summary.json` (ranges, paired deltas, catalytic collapse, Kabsch summary), `verified_numbers.json` (headline numbers, SHA-256 of tables, job checks) |
| `02_make_fig1_af3_benchmark.py` | `results/af3_20model_table.csv` | `figures/fig1_af3_4run_20model_benchmark.png` (300 dpi; 3780×2460 px) + `.pdf` |
| `03_make_fig2_locus_and_survey.py` | `results/phase1_survey_summary.json` | `figures/fig2_karl1_locus_and_phage_survey.png` (300 dpi; 3960×2670 px) + `.pdf` |
| `04_make_fig3_catalytic_geometry_rmsd.py` | `results/af3_20model_table.csv`, `results/af3_20model_table.json` | `figures/fig3_catalytic_triad_geometry_and_rmsd.png` (300 dpi; 3840×2520 px) + `.pdf` |
| `05_build_ko_pdf.py` | `figures/*.png`, `results/*.json` (not read directly; numbers embedded in the builder), Noto Sans/Serif KR fonts under `reports/assets/fonts/` | `MANUSCRIPT_KO.pdf` (Korean PDF; cover, doc info, version history, header/footer with `업데이트` stamp) |

Raw AF3 outputs are **not redistributed** (AlphaFold Server Output Terms of Use). `01_analyze_af3_20models.py` verifies name, seed, chain sequences and chain lengths of every run against its `*_job_request.json` and against `inputs/af3_*.json` (4/4 match; `results/verified_numbers.json → job_checks`).

Metric definitions are in the docstring of `01_analyze_af3_20models.py` and in `MANUSCRIPT.md` §2.3:

- ipTM / pTM / ranking_score / has_clash / fraction_disordered: verbatim from `summary_confidences_*.json` (FUSED single chain → no ipTM).
- Cross-chain PAE minimum: min of the two off-diagonal entries of `chain_pair_pae_min` (A→B, B→A); FUSED monomer reports within-chain PAE min (0.76 Å) for reference only.
- pLDDT: mean over Cα atoms (`B_iso_or_equiv` in the mmCIF): peptide pLDDT = N12/scramble 12 aa, VidaL N16, or FUSED residues 1–12; all pLDDT = every residue.
- Catalytic distances (Å): Cys Cα–Asp Cα (block F), Cys Sγ–His ND1 (block B), Cys Cα–Asn Cα (block G, C-terminal HN); N12 Cys1 / scramble Cys4 / fused Cys1 / VidaL N16 Cys1; KARL-1 His60/Asp107/Asn130 (fused His72/Asp119/Asn142), VidaL His61/Asp104/Asn123.
- Interface (2-chain runs): minimum heavy-atom distance; peptide residues ≤4.5 Å from C-intein; C-intein residues contacted ≤4.5 Å; peptide–C-intein backbone N/O pairs ≤3.5 Å (H-bond proxy).
- β-extended interior peptide residue: −160° ≤ φ ≤ −50° and 100° ≤ ψ ≤ 180°.
- Kabsch Cα RMSD: SVD fit (no reflection); within-run 5×5 (142 / 142 / 139 / 142 Cα); N12 vs FUSED 5×5 over 142 matched Cα (B 1–12 → fused 1–12; A 1–130 → fused 13–142), plus 130-Cα C-intein and 12-Cα N12 sub-matrices; per-residue Cα deviation for N12 m0 vs FUSED m0 and its 25-pair mean/max envelope.
- 6VGV crystal: **no direct RMSD/overlay computed.** AF3 template-hit records: VidaL chain B template = 6VGV, chain A = 7CFV; N12 chain B = 5NHX, chain A = 1DQ3/6QAZ/2LWY; scramble chain B = 7A4A; fused = 6QAZ/1DQ3/6Y75.

## Phase 1 (`phase1/`) — locus / domain / 73-genome survey

Working copies of `research/intein-306/scripts/` (`analyze_survey.py`, `make_inputs.py`, `survey_acinetobacter_phages.py`). They expect the original directory layout (`research/intein-306/data/` — 30 MB GenBank cache, not redistributed) and write to `research/intein-306/results/`. The survey output used in this package is copied verbatim to `results/phase1_survey_summary.json` (re-running `analyze_survey.py` on the local data reproduces it exactly: 73 genomes, 60 motif-positive, 59 intact, 1 split, +1 Cys 60/60, 7 context variants).

## Reproduction

```bash
cd publish/karl1-306-mini-intein-audit
python3 scripts/00_verify_phase1_locus.py
python3 scripts/01_analyze_af3_20models.py
python3 scripts/02_make_fig1_af3_benchmark.py
python3 scripts/03_make_fig2_locus_and_survey.py
python3 scripts/04_make_fig3_catalytic_geometry_rmsd.py
python3 scripts/05_build_ko_pdf.py
```

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `biopython>=1.80`, `reportlab>=4.0`, `pymupdf>=1.24`.
