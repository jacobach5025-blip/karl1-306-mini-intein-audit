# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.0.0 · 업데이트: 2026-12-27 13:32 KST**

> **Status note (업데이트: 2026-12-27 13:32 KST).** This is the **public preprint package** — GitHub [jacobach5025-blip/karl1-306-mini-intein-audit](https://github.com/jacobach5025-blip/karl1-306-mini-intein-audit) (Release `v1.0.0`), archived on Zenodo at record [25675977](https://zenodo.org/records/25675977): **Version DOI [10.5281/zenodo.25675977](https://doi.org/10.5281/zenodo.25675977)** (Concept DOI [10.5281/zenodo.25675976](https://doi.org/10.5281/zenodo.25675976)). **Four** AlphaFold Server inputs were executed by the author: (i) `af3_karl1_Cintein_N12_complex.json` — KARL-1 C-intein(130) × N12 peptide `CLTPDTKVEILV`, seed **30601**, 5 models; (ii) `af3_karl1_Cintein_scramble12_complex.json` — C-intein(130) × composition-matched scramble12 `LLTCVTVIDPEK`, seed **30602**, 5 models; (iii) `af3_karl1_intein_fused_N12C_monomer.json` — N12+C130 fused 142-aa single chain, seed **30603**, 5 models; (iv) `af3_vidal_Cintein123_N16_poscontrol.json` — VidaL C-intein(123) × VidaL N16 `CLPKEAVVQIRLTKKG`, seed **30604**, 5 models — **20 models in total**.

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-27 (KST) that independently audits Claude Conjecture #306 (KARL-1 split intein; 12-aa N-intein). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint — GitHub Release `v1.0.0`; Zenodo record [25675977](https://zenodo.org/records/25675977) (v1.0.0 Version DOI [10.5281/zenodo.25675977](https://doi.org/10.5281/zenodo.25675977); Concept DOI [10.5281/zenodo.25675976](https://doi.org/10.5281/zenodo.25675976)).

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON/CSV files in `results/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #306 was searched in public indexes on 2026-12-27 (Zenodo 36 cached records, GitHub, Europe PMC, PostPrint, cached general web); **no prior independent audit was found (0 teams)** within those indexes (X not searched). This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #306: Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues*, Version 1, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/306> (status conjecture/Open).
- **Sohail** — Zenodo **10.5281/zenodo.25577643** (2026-12-23), "Agentic Multimodal Triage…"; ranks #306 first (conservation 91/100, plausibility 82/100) and states it is *"prioritization aids and not evidence for or against any conjecture"*. Its suggested follow-up (co-expression + splice-junction targeted MS) coincides with our recommendation. **Not an audit.**
- **Burton, Haugbro, Parisi & Muir** — *Live-cell protein engineering with an ultra-short split intein*, PNAS **117**, 12041–12049 (2020), doi:10.1073/pnas.2003613117 — VidaL 16-aa N-intein, PDB **6VGV/6VGW**.
- **Pasch et al.** — PolB16_OarG 15-aa N-intein (Chem. Sci. 2023; PDB 8CPN/8CPO).
- **Jansen et al.** (2018, Sci. Rep.) — KARL-1 genome (GenBank MH713599.1 / RefSeq NC_049441.1).
- **Crona et al.** (2010, Nucleic Acids Res.) — split NrdA halves that assemble without splicing; **Dassa et al.** (2009) — split intein with a free-standing nuclease; **Lin et al.** (2013) — engineered 10–12-aa S1 split inteins (as cited in [1]).
- **gp41-1 intein** — PDB 6QAZ (1.02 Å); **Spl DnaX mini-intein** — PDB 7CFV; **Npu DnaE** — PDB 4QFQ.
- An **Anthropic Exploration Grant information page** at `atomgrants.com` mentions #306 (grant notice, not an audit).

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (four completed jobs: `KARL1_Cintein130__N12peptide`, seed 30601, 5 models; `KARL1_Cintein130__N12scramble`, seed 30602, 5 models; `KARL1_intein_fused_142aa`, seed 30603, 5 models; `VidaL_Cintein123__N16peptide`, seed 30604, 5 models — 20 models total).** The summary confidence metrics (ipTM/pTM, chain pTM, chain-pair ipTM, chain-pair PAE minimum, fraction_disordered, has_clash), PAE-derived statistics, pLDDT values, contacts, distances and RMSDs reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/af3_20model_table.csv`, `results/af3_20model_table.json`, `results/af3_summary.json`, `results/verified_numbers.json`, `figures/fig1_af3_4run_20model_benchmark.png`, `figures/fig2_karl1_locus_and_phage_survey.png` and `figures/fig3_catalytic_triad_geometry_and_rmsd.png` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (CIF), full_data JSON, PAE matrices or MSAs are redistributed.** AF3 reports neither ΔΔG nor binding affinity. AF3 does not prove catalysis or binding: **in vitro splicing was not tested**; the composition-matched scramble negative control also receives ipTM 0.74–0.77 and docks the same HINT β-sheet edge (10–11 contacts, 15–16 backbone H-bonds), and only the catalytic geometry (a 6–9 Å collapse for the scramble) separates N12 from the scramble. The VidaL positive-control job used PDB 6VGV as the structure template for its peptide chain (7CFV for the C-intein), whereas the N12/scramble peptide chains had no intein template (5NHX/7A4A template hits) — the positive control is template-informed and not symmetric with the test jobs. No direct RMSD against the 6VGV experimental coordinates was computed. Five models per job share one seed and are not independent biological replicates.
- **AlphaFold Server inputs.** The four job-request JSONs in `inputs/` match the submitted `job_request.json` files (names, seeds 30601/30602/30603/30604, chain sequences and lengths 130+12, 130+12, 142, 123+16; verified by `scripts/01_analyze_af3_20models.py`, `results/verified_numbers.json → job_checks`). Submitting AF3 jobs requires compliance with the AlphaFold Server Output Terms of Use.
- **Public databases.** NCBI RefSeq/GenBank (`NC_049441.1`, `MH713599.1`, 73 *Acinetobacter* phage genomes, `NC_071039.1`), InterPro precomputed records (`A0A385IIF8`, `A0A385IIG2`), RCSB PDB (6VGV, 6VGW, 6QAZ, 8CPN, 8CPO, 7CFV, 4QFQ), UniProt/UniParc (`A0A6J5L144`, `A0A6J5NUF0`, `UPI0014632733`, `UPI00146465E2`) were queried on 2026-12-27; records remain subject to their providers' terms. No individual-level human data are involved.

## 5. What this package does NOT claim

1. No priority claim ("first audit" beyond the scoped 0-team statement for the searched indexes; X not searched).
2. No claim that the 12-aa N-intein **splices, binds or catalyses** — in vitro splicing activity is untested, and AF3 is a structural-compatibility prediction, not catalysis or binding evidence.
3. No claim that AF3 confidence metrics (ipTM 0.94–0.95) or interface contacts are sequence-specific: the composition-matched scramble also docks the same β-sheet edge with ipTM 0.74–0.77; only the catalytic geometry separates them (6–9 Å collapse).
4. No claim that the conjecture's population-genetic evidence (195 groups, 188/195 Cys1, 51 synonymous Cys1 substitutions, dN/dS 0.13 / 0.15, 8 raw reads, four SRA relative assemblies) was reproduced — it is **[미확인]**; the 73 cultured phage genomes (1 split = KARL-1 among 60 motif-positive genomes) neither confirm nor refute it.
5. No claim of a direct structural comparison to the 6VGV crystal structure (no direct RMSD was computed); the VidaL comparison is AF3-predicted vs AF3-predicted, and the VidaL control was templated on 6VGV.
6. No claim that the five models of a job are independent replicates (one seed per job).
7. No wet-lab or clinical claim; not medical advice.

## 6. Licences

- **Code** (`scripts/`): MIT Licence — `LICENSE`.
- **Manuscript, derived results, figures and AF3 input JSONs** (`MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/`, `figures/`, `inputs/`): Creative Commons Attribution 4.0 International — `LICENSE-DATA`, except that AlphaFold Server output (and derivatives thereof) remains subject to the AlphaFold Server Output Terms of Use (§4).
- **Source data** remain subject to their providers' terms. No individual-level human data are redistributed.
