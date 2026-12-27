# An independent computational audit of Claude Conjecture #306 (KARL-1): a four-run, 20-model AlphaFold Server benchmark of a 12-residue N-intein docked to the 130-residue C-intein, an Acinetobacter phage RNR insertion-site survey, and a scoped prior-audit ledger

**Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** 0009-0007-7658-6561
**Version:** 1.0.0 · **Resource type:** Preprint (computational; not peer reviewed; no wet-lab data)
**DOI:** [10.5281/zenodo.25675977](https://doi.org/10.5281/zenodo.25675977) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25675976](https://doi.org/10.5281/zenodo.25675976); Zenodo record <https://zenodo.org/records/25675977>)
**Status:** public preprint — GitHub [jacobach5025-blip/karl1-306-mini-intein-audit](https://github.com/jacobach5025-blip/karl1-306-mini-intein-audit), Release `v1.0.0`; archived on Zenodo · **Data date:** 2026-12-27 (KST)
**업데이트: 2026-12-27 13:32 KST**
**Licence:** code MIT (`LICENSE`); manuscript, tables, figures CC BY 4.0 (`LICENSE-DATA`); AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)

> **AlphaFold Server Output Terms of Use.** Confidence metrics, PAE-derived statistics, pLDDT values, distances, contacts and RMSDs reported here are derived from AlphaFold Server outputs and remain subject to the AlphaFold Server Output Terms of Use at <https://alphafoldserver.com/output-terms>. No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed in this package.

> **Honest-scope notice (업데이트: 2026-12-27 13:32 KST).** In the public indexes searched on 2026-12-27 (Zenodo, GitHub, Europe PMC, PostPrint and cached general web) **no prior independent audit of Conjecture #306 was found (0 teams)**; this is a statement about those indexes only (X was not searched) and is **not a priority claim**. One Zenodo record mentions #306 — Sohail's "Agentic Multimodal Triage" (`10.5281/zenodo.25577643`) — but its author states it is *"not evidence for or against any conjecture"*. The conjecture's population-genetic evidence (195 groups, 188/195 Cys1, Cys1 codon substitutions, dN/dS, 8 raw reads) is **not reproducible from the public data held here** and is marked **[미확인]** throughout. No wet-lab experiment was performed: **in vitro splicing activity is untested**. AF3 output is a structural-compatibility prediction, not proof of catalysis or binding. The five models of a job share one seed and are **not independent biological replicates**.

---

## Abstract

**Background.** Claude Conjecture #306 (Version 1, 17 December 2026) proposes that the *Acinetobacter* phage KARL-1 (`NC_049441.1` / `MH713599.1`, 166,560 bp) encodes the aerobic ribonucleotide reductase large subunit NrdA as two genes separated by an 879-nt gap, with an N-terminal split-intein fragment (N-intein) of **only 12 residues** (`CLTPDTKVEILV`) — shorter than any split intein reported in nature (15 aa PolB16_OarG; 16 aa VidaL). The conjecture reports a **1,308-nt in-frame insertion** before NrdA codon 287, a metagenomic survey of 364 loci → 195 groups with 188/195 starting with Cys1, Cys1-codon conservation (51 substitutions all synonymous) and purifying selection (C-intein dN/dS 0.13).

**Methods.** *Phase 1 (sequence/locus):* exact recomputation of the locus arithmetic, motif/domain content (precomputed InterPro records), global alignment to the gp41-1 intein (PDB 6QAZ), and a survey of **73 complete *Acinetobacter* phage genomes ≥120 kb** (deduplicated GenBank) for the NrdA insertion-site motif. *Phase 2 (AlphaFold Server, AF3):* four jobs, five models each (20 models; seeds 30601–30604): (i) **test** — KARL-1 C-intein (130 aa) + N12 peptide; (ii) **negative control** — same C-intein + composition-matched scramble12 (`LLTCVTVIDPEK`); (iii) **reference** — single-chain N12+C130 fused construct (142 aa); (iv) **positive control** — VidaL C-intein (123 aa) + VidaL N16 peptide (`CLPKEAVVQIRLTKKG`). Every metric — ipTM, pTM, cross-chain PAE minimum, Cα pLDDT, catalytic distances (Cys Cα–Asp Cα; Cys Sγ–His ND1; Cys Cα–Asn Cα), interface contacts, backbone H-bond proxies, β-extension dihedrals and all Cα Kabsch RMSDs — was recomputed directly from the raw AF3 outputs in Python (`scripts/01_analyze_af3_20models.py`).

**Results.** *(1) Locus arithmetic — confirmed with zero error.* The insertion spans `NC_049441.1` 41,811–43,118 = **1,308 nt = 36 (N12) + 3 (stop) + 879 (gap) + 390 (C-intein) = 436 codons**, in-frame before NrdA codon 287, with N12 `CLTPDTKVEILV` (Cys1 = TGC) and +1 residue Cys131 (TGT). Among **73** *Acinetobacter* phage genomes, **60/73** carry the insertion-site motif `…CSQGGIRK…`; the +1 residue is **Cys in 60/60**; 59 genomes have an intact NrdA (56×803, 2×804, 1×750 aa) and the **only split NrdA is KARL-1 (1/73)**; 13 genomes have no motif. The virtual 803-aa spliced product is **796/803 (99.1 %)** identical to an intact homolog (UYL85993.1, OP585103; 0 indels). *(2) C-intein is a canonical HINT fold.* InterPro: Hint domain `cd00081` (4–130), intein C-terminal splicing region `IPR030934` (107–131); the catalytic residues map 1:1 onto gp41-1 (33.0 % identity over 115 aligned columns): His63→His60, Asp107→Asp107, Thr123→Thr128, His124→His129, Asn125→Asn130. *(3) AF3 20-model benchmark.* **N12 test:** ipTM **0.94–0.95** (mean 0.942), pTM 0.92–0.93, cross-chain PAE minimum **0.80 Å in 5/5**, N12 pLDDT (Cα) **98.70–98.74**, catalytic distances **Cys1Cα–Asp107Cα 4.65–4.76 Å**, **Cys1Sγ–His60ND1 6.02–6.15 Å**, **Cys1Cα–Asn130Cα 7.78–7.82 Å**; all 12 peptide residues contact the C-intein (≤4.5 Å; 17–18 backbone N/O pairs ≤3.5 Å; 8/10 interior residues β-extended). **Fused reference:** 142-aa single-chain fold pTM 0.92–0.93, all-Cα pLDDT 97.20–97.29, N12 96.26–96.48; distances 4.59–4.84 / 5.61–5.88 / 7.45–7.81 Å. **Split vs fused overlay:** over 142 matched Cα atoms, 5×5 **Kabsch RMSD 0.577–0.638 Å** (m0–m0 **0.620 Å**); excluding the junction residue (C-intein Met1, 6.20 Å) **0.340 Å**; mean per-residue deviation 0.313 Å. **VidaL positive control:** ipTM 0.93, PAE min 0.79–0.80 Å, N16 pLDDT 97.19–97.24, distances 4.75–4.94 / 5.97–6.26 / 6.78–7.32 Å. **Scramble negative control — the critical caveat:** the composition-matched scramble also docked onto the same β-sheet edge with high confidence — **ipTM 0.74–0.77**, pTM 0.87–0.89, PAE min 1.69–2.21 Å, peptide pLDDT **80.59–84.20**, 10–11 peptide residues in contact, 15–16 backbone H-bond proxies — **yet its Cys4 sits 11.93–12.12 Å (Cα–Cα) from Asp107, 15.07–15.16 Å (Sγ–ND1) from His60 and 13.70–14.30 Å (Cα–Cα) from Asn130**: the catalytic geometry collapses by **6–9 Å** (paired Δ = −7.33, −9.02, −6.17 Å; 5/5 models). N12 − scramble: ipTM **+0.184** (5/5), PAE minimum **−1.14 Å** (5/5), peptide pLDDT **+16.2** (5/5). *(4) Prior-audit ledger.* Zenodo (36 cached records): only the Sohail triage mention; GitHub: 0 repositories; Europe PMC: 0 relevant papers; PostPrint: triage mirror only; general web: triage mirror, an Anthropic Exploration Grant information page (`atomgrants.com`) and the conjecture page itself. **Scoped statement: 0 prior audits in the searched public indexes (not a priority claim); X not searched [미확인].**

**Conclusion.** The 12-residue N-intein hypothesis **passes a structural-plausibility check**: AF3 places N12 as an extra β-strand completing the HINT β-sheet, in a pose essentially identical to the covalently fused 142-aa reference (0.620 Å over 142 Cα; 0.340 Å outside the junction), with Cys1 positioned for the block-B His / block-F Asp / block-G Asn catalytic apparatus (distances in the same range as the fused reference and the VidaL positive control). This is **not** evidence of catalysis, binding or splicing: no in vitro splicing was done; the five models share one seed; the scramble negative control still receives ipTM 0.74–0.77 and binds the same β-sheet edge, so **confidence metrics and interface contacts alone cannot establish sequence specificity — only the catalytic geometry separates N12 from scramble (6–9 Å)**; and the conjecture's population-genetic evidence remains **[미확인]**. The decisive next step is a wet-lab trans-splicing assay with synthetic N12 peptide and C-intein–extein construct (or co-expression with junction-peptide targeted MS).

**Keywords:** KARL-1, Acinetobacter phage, NrdA, ribonucleotide reductase, split intein, 12-residue N-intein, HINT domain, Claude Conjecture #306, AlphaFold Server, AlphaFold 3, VidaL, positive control, composition-matched scramble, Kabsch RMSD, catalytic triad

---

### Document information

| Item | Value |
| --- | --- |
| Title | An independent computational audit of Claude Conjecture #306 (KARL-1): a four-run, 20-model AlphaFold Server benchmark of a 12-residue N-intein docked to the 130-residue C-intein, an Acinetobacter phage RNR insertion-site survey, and a scoped prior-audit ledger |
| Author | Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 |
| Version · resource type | v1.0.0 · **Preprint** (computational; not peer reviewed; no wet-lab data) |
| DOI | [10.5281/zenodo.25675977](https://doi.org/10.5281/zenodo.25675977) (v1.0.0 Version DOI) · [10.5281/zenodo.25675976](https://doi.org/10.5281/zenodo.25675976) (Concept DOI) |
| Status | public preprint — GitHub Release `v1.0.0` · Zenodo record 25675977 |
| **업데이트** | **업데이트: 2026-12-27 13:32 KST** |
| Data date | 2026-12-27 (KST): AF3 outputs of 4 jobs (20 models), NCBI RefSeq/GenBank, InterPro precomputed records, RCSB PDB, UniProt/UniParc |
| AF3 inputs | 4 submitted jobs (`inputs/`, 4 JSON files): C-intein(130) + N12 (seed 30601); C-intein(130) + scramble12 (30602); fused N12+C130 142 aa (30603); VidaL C123 + N16 (30604) |
| Licence | code MIT; text, tables, figures CC BY 4.0; AF3-derived data under AlphaFold Server Output Terms of Use |
| Status | computational preprint; no wet-lab data; medical advice not given |

**Version history**

| Version | Date · update | Changes |
| --- | --- | --- |
| **v1.0.0** | 2026-12-27 · **업데이트: 2026-12-27 13:32 KST** | First build of the #306 package (public GitHub repository + Release `v1.0.0`; Zenodo v1.0.0 Version DOI 10.5281/zenodo.25675977, Concept DOI 10.5281/zenodo.25675976): Phase 1 locus/survey re-verification (1,308 nt, 73-genome survey, +1 Cys 60/60); four-run, 20-model AF3 benchmark recomputed from raw output (`scripts/01_analyze_af3_20models.py` → `results/af3_20model_table.csv/.json`, `af3_summary.json`, `verified_numbers.json`); Figures 1–3 (300 dpi PNG + PDF); `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md`; local git single commit; DOI metadata recorded in `README.md`, `CITATION.cff`, `NOTICE.md`, `MANUSCRIPT.md`, `LICENSE-DATA`. |

---

## 1. Introduction

### 1.1 The conjecture

Claude Conjecture #306 (Anthropic, Version 1, 17 December 2026; `content_sha256 4f33d889…c633c`, status conjecture/Open; <https://conjectures.claude.com/genome-gazing/306>) is titled *"Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues"* [1]. Its card states: *"N-terminal intein fragments usually have about 100 residues, but one predicted in phage KARL-1 has only 12, fewer than any reported in nature."* The conjecture makes six claims:

| # | Conjecture claim | Evidence offered in [1] |
| --- | --- | --- |
| C1 | KARL-1 encodes aerobic RNR large-subunit NrdA in two genes separated by an 879-nt gap; the first gene ends in an N-intein, the second starts with a C-intein; Cys1, block-B His, block-F and the terminal His–Asn are present, followed by +1 Cys. | `MH713599` / `NC_049441`, `YP_009881478.1` / `YP_009881480.1` |
| C2 | Four independent projects' relative genome assemblies share the same N-intein, gap length and C-intein start. | ERR10789811 (PRJEB40383), SRR22356103 (PRJNA903810), SRR10769897 (PRJNA591725), SRR35305817 (PRJNA1321884) |
| C3 | Relative to intein-free sister phages and 36 public phage genomes (23 species; ≥88 % flanking identity), the insertion is **exactly 1,308 nt in-frame**, starts 12 codons before the first-gene stop, and is shorter than the natural minimum (15 residues). | 13 sequencing runs; 36 genomes |
| C4 | Large-scale search: 364 loci → **195 groups** (90 % identity), N-intein 12–20 aa; **188/195 start with Cys1** (control 7/19); the Cys1 codon shows **51 substitutions, all synonymous**, while the next codon has 23/102 nonsynonymous. | JGI IMG/VR, ENA, INPHARED; 45 C-intein queries |
| C5 | Purifying selection: C-intein dN/dS **0.13** (16 loci, 95 % CI 0.09–0.21) vs adjacent enzyme 0.05; NrdA N-intein codon 2–12 dN/dS 0.15 (overall 0.47, uncertain); **no intact nrdA** among 58 contigs ≥30 kb. | Nei–Gojobori dN/dS, 16/8 loci |
| C6 | Raw reads: 8 reads from 2 runs cover the stop codon and C-intein start codon and all support the split (no indel); a second NrdA locus contains a nuclease gene in a 1,071-nt gap reduced to 227 nt in a variant phage. | SRR29250068, ERR15663686, SRR23702527, etc. |
| — | Conjecture-stated limitations: splicing untested; split NrdA halves may work without splicing (Crona 2010); 12 aa may be too short to bind or fold. | refs [8] etc. of [1] |

### 1.2 Scope of this audit and the prior-audit ledger

This package asks a narrow set of questions that can be answered **computationally from public data and AlphaFold Server**: (i) is the locus arithmetic exact, and is the +1 Cys a conserved residue of the enzyme? (ii) is the 130-aa C-intein a canonical HINT fold with a proper catalytic apparatus? (iii) does AF3 place the 12-aa N-peptide onto the C-intein in the β-strand-augmented HINT topology seen in a fused reference, relative to a natural 16-aa N-intein positive control (VidaL) and a composition-matched scramble negative control? It does **not** test catalysis, binding or splicing, and it does not re-run the conjecture's metagenomic population genetics.

**Table 1. Prior-audit ledger (searched 2026-12-27; scoped to the public indexes listed).**

| Source | Search performed | Finding related to #306 | Verdict |
| --- | --- | --- | --- |
| **Zenodo** | "Claude Conjectures/Conjecture" 36 records (cached list, 2026-12-27 11:40) + topic queries | One record only: **Sohail 2026-12-23, `10.5281/zenodo.25577643`** ("Agentic Multimodal Triage…"), which ranks #306 first (conservation 91/100, plausibility 82/100, of 20) and states it is *"prioritization aids and not evidence for or against any conjecture"*. Suggested follow-up: co-express the two protein pieces and targeted-MS the splice-junction peptide. | not an audit |
| **GitHub** | `claude+conjecture+306`, `conjecture+306`, `KARL-1+intein`, `intein+306+conjecture`, `claude-conjectures+intein`, `split+intein+conjecture` | 0 repositories | **0 audits** |
| **Europe PMC** | `"KARL-1" AND intein` (5, unrelated); `"KARL-1" AND "ribonucleotide reductase"` (3, unrelated); `"short N-intein"` (1 → Burton 2020 PNAS [2]); `"PolB16" AND intein` (2 → Pasch 2023 [3], Humberg 2026) | 0 papers or preprints on KARL-1 intein | **0 audits** |
| **PostPrint** | scout log (2026-12-27 11:41) | only the Sohail triage mirror (`postprint.net/sources/01a2a436-…`) | 0 dedicated audits |
| **General web (cached)** | `"Claude Conjecture" 306 intein OR "KARL-1" "12-residue" N-intein` | (a) Sohail triage mirrors (alphaXiv, PostPrint); (b) an Anthropic Exploration Grant information page at `atomgrants.com` (USD 120k cash + USD 100k Claude credits; opened 2026-12-17, review from 2027-01) — grant notice, not an audit; (c) the conjecture page itself | not an audit |
| **X (Twitter)** | not searched | — | **[미확인]** |

**Scoped conclusion.** As of 2026-12-27, **no prior independent audit of Conjecture #306 was present in the searched public indexes (0 teams)**. The only record mentioning #306 besides the conjecture is a non-evidentiary prioritisation triage [4]. This is a scoped index statement, not a priority claim; X was not searched and indexes lag.

---

## 2. Methods

### 2.1 Phase 1 — locus arithmetic, domain content, alignment and 73-genome survey

- **Genomes.** RefSeq `NC_049441.1` (= GenBank `MH713599.1`, *Acinetobacter* phage KARL-1, 166,560 bp, taxid 2301662; 253 annotated CDS, matching the 253 ORFs of the original genome report [5]) and 73 complete *Acinetobacter* phage genomes ≥120 kb from GenBank (deduplicated accession list). All Phase 1 locus assertions below are re-checked by `scripts/00_verify_phase1_locus.py` → `results/phase1_locus_verification.json`.
- **Locus arithmetic.** 1-based coordinates of `YP_009881478.1` (frag1), `YP_009881480.1` (frag2), the internal gap ORF `YP_009881479.1`, the N-intein, stop, gap, C-intein and +1 codon were extracted from the GenBank records; the virtual trans-splicing product (frag1 1–286 + frag2 131–647) was aligned globally (BLOSUM62) against intact homologs. The N12 peptide was searched locally against the 803-aa intact homolog (best local BLOSUM62 score 17, a 10-aa partial match = background).
- **Domains/motifs.** Precomputed InterPro records `A0A385IIF8` (frag2) and `A0A385IIG2` (frag1); InterProScan batch/BLAST REST endpoints were unavailable on the audit date and CDD batch was reCAPTCHA-blocked, so precomputed InterPro entries, RCSB PDB metadata and local Biopython alignments were used instead. gp41-1 (PDB 6QAZ, 125 aa) was aligned with a BLOSUM62 global alignment.
- **Phage survey.** For every CDS translation of every genome, the insertion-site motif `CSQGGIRK` was located; a genome was classed as *intact* (motif in an NrdA-like ORF with ≥120 aa on both sides; 59 genomes), *split* (the KARL-1 two-gene arrangement; 1 genome), or *no motif* (13 genomes). The 20-aa context `p[i-5:i+15]` and the **+1 residue** `p[i+5]` were tabulated (`scripts/phase1/analyze_survey.py` → `results/phase1_survey_summary.json`).
- **Short-N cases already recorded in Phase 1 (context).** PA5oct jumbo phage (`NC_071039.1`, 286,783 bp) carries a split UvsX-like recombinase with a **17-aa N-intein** (`CLPETAKVKIRLSKKQS`; C-intein 128 aa; +1 Ser); the joined 359-aa virtual protein is 32.3 % identical to T4 UvsX (`P04529`). Two "other records" from [1] (`A0A6J5L144`, `A0A6J5NUF0`) are now inactive in UniProt; their UniParc sequences (`UPI0014632733`, 396 aa; `UPI00146465E2`, 392 aa) end in `…SSHN|TGVGKSL…` (intein terminal HN + +1 Thr before a Walker-A P-loop). These are reported as context, not re-audited here.

### 2.2 AlphaFold Server job design (four jobs, 20 models)

All jobs used the `alphafoldserver` dialect, version 3, `useStructureTemplate: true`, one seed each, **five models per job** (AF3 default). Job requests were cross-checked against the submitted `*_job_request.json` files: names, seeds, chain sequences and chain lengths matched in all four runs (`results/verified_numbers.json → job_checks`).

**Table 2. AF3 runs (4 jobs × 5 models = 20 models).**

| Key | Job name | Chain A | Chain B | Total residues | Seed | Role |
| --- | --- | --- | --- | ---: | --- | --- |
| **N12** | `KARL1_Cintein130__N12peptide` | KARL-1 C-intein 1–130 (`MQTKVIEIKD…VLTHN`) | N12 `CLTPDTKVEILV` (12 aa, Cys1) | 142 | 30601 | **test** |
| **SCR** | `KARL1_Cintein130__N12scramble` | same C-intein 1–130 | scramble `LLTCVTVIDPEK` (12 aa, Cys at position 4; composition-identical: C1 L2 T2 P1 D1 K1 V2 E1 I1; MW 1,330.6 Da; pI 4.37) | 142 | 30602 | **composition-matched negative control** |
| **FUSED** | `KARL1_intein_fused_142aa` | single chain N12+C-intein 142 aa (`CLTPDTKVEILV` + C-intein) | — | 142 | 30603 | **fused reference** (no docking needed: does the 142-aa sequence fold into the HINT topology?) |
| **VIDAL** | `VidaL_Cintein123__N16peptide` | VidaL C-intein 1–123 (PDB 6VGV position 20–142, native Asn123 restored) | VidaL N16 `CLPKEAVVQIRLTKKG` (PDB 6VGV position 4–19, native Cys1 restored) | 139 | 30604 | **positive control** (natural 16-aa N-intein) |

Notes. (i) The VidaL sequences were taken from PDB `6VGV` (VidaL intein, 145 aa = `ESG`+intein+`SGK` C-extein; the crystallised construct carries C4A and N142A; the active native Cys1 and Asn123 were restored). (ii) The fused construct `N12`+`C130` is an artificial single chain used only as a structural reference; its junction (Val12–Met13 peptide bond) is absent in the split complex. (iii) In the N12 and VIDAL runs AF3 registers the two chains as A = C-intein, B = peptide; in the FUSED run the whole 142-aa sequence is one chain (A).

### 2.3 Recomputation of all 20 models

All quantities were recomputed in `scripts/01_analyze_af3_20models.py` from the raw AF3 outputs (`summary_confidences_*.json` and `model_*.cif`); no summary numbers were copied from AF3 logs.

- **Confidence.** `iptm`, `ptm`, `ranking_score`, `has_clash`, `fraction_disordered` as reported in `summary_confidences_*.json` (a single-chain FUSED job has no ipTM). **Cross-chain PAE minimum** = min of the two off-diagonal entries of `chain_pair_pae_min` (A→B and B→A); the FUSED monomer's within-chain PAE minimum (diagonal, 0.76 Å) is reported for reference only.
- **pLDDT** = mean over Cα atoms (mmCIF `B_iso_or_equiv`): *peptide pLDDT* is the N12/scramble 12 aa, the VidaL N16, or residues 1–12 of the fused construct; *all pLDDT* is every residue of the model.
- **Catalytic distances** (Å): Cys Cα–Asp Cα (block F), Cys Sγ–His ND1 (block B), Cys Cα–Asn Cα (block G, C-terminal HN). Cys is N12 Cys1 / scramble Cys4 / fused Cys1 / VidaL N16 Cys1; His/Asp/Asn are KARL-1 C-intein His60/Asp107/Asn130 (fused His72/Asp119/Asn142) and VidaL His61/Asp104/Asn123.
- **Interface** (two-chain runs): minimum heavy-atom distance; number of peptide residues with any heavy atom ≤4.5 Å of chain A; number of chain-A residues contacted; number of peptide-backbone-to-chain-A-backbone N/O pairs ≤3.5 Å (H-bond proxy).
- **β-extension.** Interior peptide residues with −160° ≤ φ ≤ −50° and 100° ≤ ψ ≤ 180° (backbone dihedrals from mmCIF).
- **Kabsch Cα RMSD.** Optimal rigid-body superposition (SVD Kabsch, reflection excluded) over all Cα atoms: within-run 5×5 over 142 (N12, SCR), 142 (FUSED), 139 (VIDAL) Cα; **N12 vs FUSED 5×5 over 142 matched Cα** (chain B 1–12 → fused 1–12; chain A 1–130 → fused 13–142), with 130-Cα (C-intein) and 12-Cα (N12) sub-metrics; per-residue Cα deviation for N12 m0 vs FUSED m0 and its 25-pair mean/max envelope.
- **6VGV crystal structure.** No direct RMSD or overlay against the 6VGV experimental coordinates was computed in this package (the 6VGV coordinate file was not retained locally; only the AF3-predicted VidaL run was analysed). The AF3 template-hit files show that the VidaL job's chain B was templated on **6VGV** (and chain A on 7CFV); the N12/scramble jobs had no intein template for their peptide chain (5NHX for N12, 7A4A for scramble) — the positive control is therefore template-informed for the peptide and is not a symmetric blind-docking control.

### 2.4 Software

Python 3.12 · numpy 2.5.4 · pandas 3.1.2 · matplotlib 3.11.2 · Biopython 1.89 · ReportLab 5.1.0 · PyMuPDF 2.1. Reproduction: see `scripts/README.md`.

---

## 3. Results

### 3.1 The 1,308-nt insertion is exact (Figure 2A)

**Table 3. KARL-1 NrdA locus (`NC_049441.1` = `MH713599.1`, 166,560 bp; 1-based coordinates).**

| Element | Coordinates | Length | Content |
| --- | --- | ---: | --- |
| `YP_009881478.1` (frag1, N-half of NrdA) | 40,953–41,849 (+) | 897 nt = 298 aa + TAA | 286-aa N-extein + **12-aa N-intein** |
| ↳ **N-intein** | **41,811–41,846** | 36 nt (codons 287–298) | `CLTPDTKVEILV`; **Cys1 codon TGC** |
| ↳ stop | 41,847–41,849 | 3 nt | `TAA` |
| gap | 41,850–42,728 | **879 nt** | internal ORF `YP_009881479.1` (41,849–42,748, 299 aa = **DUF7487**, PF24308, IPR055910; not a nuclease) |
| `YP_009881480.1` (frag2, C-half of NrdA) | 42,729–44,672 (+) | 1,944 nt = 647 aa + TAA | **130-aa C-intein** + 517-aa C-extein |
| ↳ **C-intein** | **42,729–43,118** | 390 nt (codons 1–130) | `M1` … `H129-N130` |
| ↳ **+1** | 43,119–43,121 | 3 nt | **TGT = Cys131** (`CSQGGIRKGSATCYW…`) |
| **Insertion total** | **41,811–43,118** | **1,308 nt** | 36 + 3 + 879 + 390 = 1,308 = **436 codons**, in-frame before NrdA codon 287 |

- **Error vs the conjecture: 0 nt.** 1,308 = 12 codon (N-intein) + 1 stop + 293 codon gap + 130 codon C-intein, all in-frame because the stop and the gap ORF are in-frame.
- **Virtual spliced product** = frag1[1–286] + frag2[131–647] = **803 aa**, 796/803 (**99.1 %**) identical to the intact homolog `UYL85993.1` (OP585103) with 0 indels. The N12 peptide has no homolog inside that 803-aa NrdA (best local BLOSUM62 score 17), i.e. N12 is an insert, not a divergent ortholog segment.
- N12 properties: 12 aa, MW 1,330.6 Da, pI 4.37, charge −1.25 at pH 7, no His, five hydrophobic residues (L/V/I/L/V).

### 3.2 73-genome Acinetobacter phage survey: +1 Cys 60/60 (Figure 2B–C)

**Table 4. Insertion-site survey of 73 complete *Acinetobacter* phage genomes (≥120 kb, deduplicated).**

| Class | Genomes | Detail |
| --- | ---: | --- |
| Insertion-site motif `CSQGGIRK` present | **60 / 73** | 59 intact + 1 split |
| ↳ **+1 residue = Cys** | **60 / 60** | no other residue at +1 |
| ↳ intact NrdA length | 59 | 56×803 aa, 2×804 aa, 1×750 aa |
| ↳ **split NrdA** | **1** | KARL-1 only (`MH713599`, `AXY82679.1`) |
| No insertion-site motif | 13 | other RNR type / no hit |
| +1 context (20 aa) | 7 variants | 33× `AAVHSCSQGGIRKGSATAYW`; 19× `…GSATCYW`; 3× `…SATMYW`; 2× `TGVHSCSQGG…`; 1× `SAVHCCSQGG…`; 1× `VLTHNCSQGG…` (KARL-1); 1× `…GSATTYW` |

The +1 Cys is therefore not novel to the split arrangement: it is the conserved Cys287 of intact NrdA in every motif-positive genome surveyed. The 20-aa context is conserved on both sides of +1 (`…VHS|C|SQGGIRKGS…` in intact NrdA; `…VLTHN|C|SQGGIRKGS…` at the KARL-1 junction). Caveat: these 73 cultured phage genomes are **not** the conjecture's metagenomic 195-group dataset; the four SRA relative assemblies cited in C2 were not checked here **[미확인]**.

### 3.3 The C-intein is a canonical HINT fold with a complete catalytic apparatus

- InterPro (`A0A385IIF8`, frag2): **Hint domain `cd00081` (4–130)**, `IPR036844` (4–131), `G3DSA:2.170.16.10` (1–126), **intein C-terminal splicing region `IPR030934` (107–131)**, `TIGR01443` (107–131); NrdA domains `IPR000788` / `PF02867` (130–626), `IPR039718` (129–562). Frag1 (`A0A385IIG2`) has ATP-cone `IPR005144` (1–90), `PF00317` (137–214), `PF02867` (218–286), `IPR039718` (1–285) and **no Hint/Intein hit** — the 12-aa N-intein is below domain-detection length.
- **gp41-1 alignment** (PDB 6QAZ, 125 aa; 1.02 Å): 115 aligned columns, **33.0 % identity**; the catalytic residues map 1:1 — gp41-1 **His63 → KARL-1 His60** (block B), **Asp107 → Asp107** (block F), **Thr123 → Thr128**, **His124 → His129**, **Asn125 → Asn130** (block G). KARL-1 C-intein histidines are at 40, 60, 114 and 129 (the terminal HN).
- Together: the 130-aa C-intein is a bona fide HINT/split-intein fold whose block B/F/G residues are present and correctly ordered; the conjecture's own caveat that the 12-aa N-intein is below domain-detection length is consistent with what we observe.

### 3.4 AF3 20-model benchmark (Figures 1, 3A; Tables 5–6)

**Table 5. Four-run, 20-model AF3 summary (range over the five models of each seed; recomputed by `scripts/01_analyze_af3_20models.py`).**

| Metric | N12 test (30601) | FUSED reference (30603) | VIDAL positive control (30604) | SCR negative control (30602) |
| --- | --- | --- | --- | --- |
| ipTM | **0.94–0.95** (mean 0.942) | — (monomer) | 0.93 (all 5) | **0.74–0.77** (mean 0.758) |
| pTM | 0.92–0.93 | 0.92–0.93 | 0.92–0.93 | 0.87–0.89 |
| Cross-chain PAE min (Å) | **0.80** (all 5) | — (within-chain 0.76) | 0.79–0.80 | 1.69–2.21 |
| Peptide pLDDT (Cα mean) | **98.70–98.74** | 96.26–96.48 (res 1–12) | 97.19–97.24 | 80.59–84.20 |
| C-intein pLDDT (Cα mean) | 98.40–98.46 | 97.27–97.37 (13–142) | 98.50–98.56 | 96.03–96.64 |
| All-residue pLDDT (Cα mean) | 98.42–98.48 | 97.20–97.29 | 98.35–98.40 | 94.72–95.59 |
| **Cys Cα – Asp Cα (Å)** | **4.65–4.76** | 4.59–4.84 | 4.75–4.94 | **11.93–12.12** |
| **Cys Sγ – His ND1 (Å)** | **6.02–6.15** | 5.61–5.88 | 5.97–6.26 | **15.07–15.16** |
| **Cys Cα – Asn Cα (Å)** | **7.78–7.82** | 7.45–7.81 | 6.78–7.32 | **13.70–14.30** |
| Min interface heavy-atom distance (Å) | 2.57–2.64 | — | 2.57–2.75 | 2.27–2.62 |
| Peptide residues contacting C-intein (≤4.5 Å) | **12 / 12** | — | 15 / 16 (res 1–15) | 10–11 / 12 |
| Peptide–C-intein backbone H-bond proxies (≤3.5 Å) | 17–18 | — | 22–23 | 15–16 |
| β-extended interior peptide residues | 8/10 | 8/10 | 12/14 | 7/10 |
| Within-run Cα RMSD to m0 (Å) | 0.117–0.219 | 0.067–0.122 | 0.103–0.176 | 0.129–0.250 |
| ranking_score · has_clash | 1.00–1.01 · 0.0 | 0.92–0.93 · 0.0 | 1.03 · 0.0 | 0.83–0.86 · 0.0 |

**N12 test — the full structural signature.** Across all five models (one seed), AF3 places the 12-aa N12 peptide on the C-intein surface in an extended β-like conformation (8/10 interior residues β-extended; 17–18 backbone N/O pairs ≤3.5 Å; all 12 peptide residues in contact, 33 C-intein residues contacted), with ipTM 0.94–0.95, PAE minimum 0.80 Å and peptide pLDDT 98.70–98.74. The catalytic geometry is in the range expected for a competent HINT active site: Cys1Cα–Asp107Cα 4.65–4.76 Å, Cys1Sγ–His60ND1 6.02–6.15 Å, Cys1Cα–Asn130Cα 7.78–7.82 Å, with all five models tightly clustered (within-run RMSD 0.117–0.219 Å).

**Fused reference and VidaL positive control.** The 142-aa fused construct folds with pTM 0.92–0.93 and all-Cα pLDDT 97.20–97.29 (N12 segment 96.26–96.48), with distances 4.59–4.84 / 5.61–5.88 / 7.45–7.81 Å — essentially the same active-site geometry as the docked split N12 complex. The natural 16-aa VidaL control (C123+N16) reproduces the same pattern (ipTM 0.93, PAE min 0.79–0.80 Å, N16 pLDDT 97.19–97.24, 15/16 peptide residues in contact, 22–23 backbone H-bond proxies, distances 4.75–4.94 / 5.97–6.26 / 6.78–7.32 Å).

**Scramble negative control — high confidence, collapsed catalytic geometry.** The composition-matched scramble12 (`LLTCVTVIDPEK`; same composition, MW and pI as N12; Cys at position 4 instead of 1) is **also docked onto the same C-intein β-sheet edge**: ipTM **0.74–0.77**, pTM 0.87–0.89, cross-chain PAE minimum 1.69–2.21 Å, peptide pLDDT 80.59–84.20, 10–11 peptide residues in contact, 15–16 backbone H-bond proxies, 7/10 β-extended. AF3 therefore fills this empty HINT β-sheet with a 12-mer **largely irrespective of sequence**: high ipTM and interface contacts are **not** sequence-specific evidence. What collapses for the scramble is the catalytic geometry: its Cys4 Cα is **11.93–12.12 Å** from Asp107 Cα, its Sγ is **15.07–15.16 Å** from His60 ND1 and its Cα is **13.70–14.30 Å** from Asn130 Cα — 6–9 Å farther than N12 in every model.

**Table 6. Paired per-model differences N12 − scramble (5 model pairs) and N12 − VidaL.**

| Metric | N12 − SCR mean Δ | per-model range | N12 − VIDAL mean Δ |
| --- | ---: | --- | ---: |
| ipTM | **+0.184** | +0.17 to +0.20 (5/5 higher) | +0.012 (5/5 higher) |
| pTM | +0.042 | +0.03 to +0.05 | −0.002 |
| Cross-chain PAE min (Å) | **−1.14** | −0.89 to −1.41 (5/5 lower) | +0.006 |
| Peptide pLDDT (Cα) | **+16.16** | +14.54 to +18.11 | +1.51 |
| C-intein pLDDT (Cα) | +2.09 | +1.82 to +2.37 | −0.12 |
| Cys Cα – Asp Cα (Å) | **−7.33** | −7.17 to −7.47 (5/5) | −0.16 (N12 smaller) |
| Cys Sγ – His ND1 (Å) | **−9.02** | −8.94 to −9.10 (5/5) | −0.01 (ns) |
| Cys Cα – Asn Cα (Å) | **−6.17** | −5.90 to −6.52 (5/5) | +0.69 (N12 larger) |
| Peptide–C-intein backbone H-bond proxies | +1.8 | +1 to +3 | −5.0 |

Descriptive only: all "n/5" counts are within one seed/job, not independent replicates.

### 3.5 Split N12 complex vs fused 142-aa reference: 0.620 Å over 142 Cα (Figure 3B–C)

**Table 7. Cα Kabsch RMSD summary (Å).**

| Comparison | Range | Notes |
| --- | --- | --- |
| N12 within-run 5×5 (142 Cα) | 0.117–0.219 | tight conformational convergence |
| FUSED within-run 5×5 (142 Cα) | 0.067–0.122 | |
| VIDAL within-run 5×5 (139 Cα) | 0.103–0.176 | |
| SCR within-run 5×5 (142 Cα) | 0.129–0.250 | |
| **N12 vs FUSED 5×5 (142 matched Cα)** | **0.577–0.638** | **m0–m0 = 0.620** |
| ↳ C-intein only (130 Cα) | 0.582–0.646 | |
| ↳ N12 peptide only (12 Cα) | 0.335–0.430 | |
| N12 m0 vs FUSED m0 per residue | mean 0.313; max 6.195 (res 13) | excl. res 13: **0.340**; excl. res 11–15: 0.297 |

The docked split complex and the covalently fused 142-aa reference are structurally the same object: all 25 N12×FUSED model pairs superpose to 0.577–0.638 Å over 142 Cα (m0–m0 0.620 Å). The single large local difference is the junction itself: fused residue 13 (= C-intein Met1, bonded to N12 Val12 in the fused chain, free N-terminus in the split chain) deviates by **6.20 Å**, with neighbours Val12 (1.42 Å), Gln14 (0.99 Å) and Thr15 (0.82 Å); excluding residue 13 the 141-Cα RMSD is **0.340 Å** (0.297 Å excluding residues 11–15). Outside the junction region (residues 13–15), the largest deviations are fused res 80 (1.29 Å), res 62 (0.77 Å) and res 63 (0.77 Å); all other residues deviate by <0.8 Å.

---

## 4. Discussion

### 4.1 What the computation supports

1. **The locus arithmetic is exact and internally consistent.** 1,308 nt = 36 + 3 + 879 + 390, in-frame before codon 287; the virtual spliced 803-aa product is 99.1 % identical (796/803) to an intact homolog; the +1 Cys is the conserved Cys287 (Cys in 60/60 motif-positive genomes); the C-intein is a canonical HINT fold with a 1:1 gp41-1 catalytic-residue mapping.
2. **AF3 supports the structural plausibility of a 12-residue N-intein.** The 12-aa peptide is placed as a β-strand augmentation of the HINT β-sheet, spanning the gap between Cys1 and the block-B His / block-F Asp / block-G Asn geometry, in a pose that matches the fused 142-aa reference to 0.620 Å (0.340 Å outside the junction) and the natural VidaL 16-aa N-intein positive control (catalytic distances all within ~1–1.5 Å of each other).
3. **Falsifiable predictions that follow:**
   - *Trans-splicing:* synthetic N12 (`CLTPDTKVEILV`) + purified C-intein–extein (e.g. C-intein–SGK–GFP or C-intein + short C-extein) should generate the junction peptide `…KNAAVHS|CSQGGIRKGS…` (targeted LC-MS/MS), whereas scrambled12 should not. Co-expression of frag1+frag2 with junction-peptide MS is the orthogonal readout.
   - *Catalytic mutants:* N12 C1A/C1S, C-intein H60A/D107A/N130A should abolish splicing; the 12-aa peptide alone should not fold stably (CD/NMR).
   - *The AF3 confidence gap is not the specificity readout:* the scramble control shows ipTM 0.74–0.77 for a non-cognate 12-mer on the same surface; a sequence-specific test must use catalytic geometry or function.
4. **What the AF3 result does not support:** any claim of catalysis, binding affinity, splicing or "the intein is proven". AF3 gives a static structural-compatibility prediction without extein, cofactors, water or chemical steps; ipTM < 0.8 thresholds do not apply the same way to two-chain vs single-chain jobs, and the FUSED job has no ipTM at all. The 5 models per job share one seed and are not biological replicates.

### 4.2 What fails as evidence — self-falsification

- **The scramble negative control also docks the same β-sheet edge** (10–11 contacts, 15–16 backbone H-bonds, 7/10 β-extended) with ipTM 0.74–0.77 and peptide pLDDT 80.6–84.2. This refutes any use of AF3 confidence alone to argue for a 12-aa N-intein: **only the catalytic geometry separates N12 from scramble (6–9 Å collapse in 5/5 models)**. Our positive claim is therefore limited to the catalytic-geometry comparison and the +1 Cys conservation.
- **The VidaL positive control is template-informed** (its peptide chain was templated on 6VGV; the N12/scramble peptide chains were not templated on any intein structure), so it is not a symmetric blind control; it only shows that AF3 can reproduce a native-like short-N-intein geometry when such a template exists.
- **No direct 6VGV experimental-coordinate overlay was computed** (see §2.3): the VidaL numbers are AF3 predictions (seed 30604), and their agreement with the KARL-1 N12 geometry is a prediction-vs-prediction comparison.

### 4.3 Relation to prior work and context

- **Natural short N-inteins.** VidaL 16 aa (PDB 6VGV/6VGW, 1.65/1.51 Å; Burton et al. 2020 [2]); PolB16_OarG 15 aa (PDB 8CPN/8CPO, 1.85/2.60 Å; Pasch et al. 2023 [3]); an engineered S1 split intein at 10–12 aa (Lin et al. 2013 [6]) shows that short synthetic N-segments can be tolerated, but is not natural. A natural 12-aa N-intein would extend the natural minimum by 3 residues (15 → 12).
- **Non-splicing split NrdA.** Crona et al. 2010 [7] describe split NrdA halves that assemble without splicing — the alternative "decayed intein / split enzyme" hypothesis remains viable until a splice is demonstrated.
- **Other short-N cases.** PA5oct 17-aa N-intein in a UvsX-like recombinase; the `A0A6J5L144`/`A0A6J5NUF0` UniParc records with `…HN|TGVGKS…` preceding a Walker-A P-loop (Phase 1 context).
- **Prior independent work on #306.** None found in the searched public indexes; the only related record is Sohail's non-evidentiary triage [4], whose suggested follow-up (co-expression + splice-junction MS) coincides with our recommendation.

---

## 5. Limitations and self-falsification

1. **The scramble negative control also enters the HINT β-sheet with ipTM 0.74–0.77** (pTM 0.87–0.89, peptide pLDDT 80.59–84.20, 10–11 contacts, 15–16 backbone H-bonds). AF3 places a 12-mer on this β-sheet edge without sequence specificity; the only quantity that separates N12 from scramble is the **catalytic geometry collapse of 6–9 Å** (Cys Cα–Asp Cα 11.93–12.12 vs 4.65–4.76 Å; Sγ–ND1 15.07–15.16 vs 6.02–6.15 Å; Cα–Asn Cα 13.70–14.30 vs 7.78–7.82 Å; 5/5). Any statement based on ipTM alone is withdrawn.
2. **In vitro splicing activity is untested.** AF3 is a structural-compatibility prediction, not proof of catalysis or binding; no wet-lab experiment was done. The central chemical question (does a 12-aa N-intein trans-splice with the 130-aa C-intein?) remains open.
3. **Five models per job are not independent biological replicates** — one seed per job (30601–30604); within-run Cα RMSD 0.067–0.250 Å shows conformational convergence, not statistical independence. All "5/5" counts are within one seed.
4. **The conjecture's population-genetic evidence could not be recomputed [미확인]:** 195 groups / 188/195 Cys1 (metagenomic assemblies and group list not public in a usable form), Cys1 codon substitution counts (51 synonymous), N-intein codon 2–12 and C-intein dN/dS (0.13 / 0.15), the 8 raw reads supporting the split, and the four SRA relative assemblies (ERR10789811, SRR22356103, SRR10769897, SRR35305817) were not reanalysed. The 73 cultured phage genomes give only 1 split (KARL-1) among 60 motif-positive genomes and therefore neither confirm nor refute the metagenomic 195-group claim.
5. **Scoped prior-audit statement, not a priority claim.** "0 prior audits" is limited to the indexed sources we searched on 2026-12-27 (Zenodo 36 cached records, GitHub, Europe PMC, PostPrint, cached general web). X (Twitter) was not searched **[미확인]**. Sohail's Zenodo triage (`10.5281/zenodo.25577643`) mentions #306 but explicitly is not evidence for or against the conjecture.
6. **6VGV comparison is not a direct structural overlay.** No RMSD against the 6VGV crystal coordinates was computed; the comparison is AF3-VidaL (seed 30604) vs AF3-KARL-1. Moreover AF3's template-hit records show 6VGV was used as the template for the VidaL peptide chain (and 7CFV for its C-intein), whereas the N12 peptide had no intein template (5NHX for chain B) — the positive control is template-informed and not symmetric with the test jobs.
7. **Other modelling caveats.** Static single-frame AF3 predictions lack the extein, cofactors, water, ions, pH and chemical steps of splicing; AF3 reports no ΔΔG or binding affinity; the fused construct is an artificial single chain whose junction residue differs by 6.20 Å from the split complex; pLDDT/ipTM calibration for two-chain vs single-chain jobs differs (the fused monomer has no ipTM).
8. **Phase 1 tool limitations.** NCBI BLASTP (C-intein vs PDB) was still `WAITING` at the audit cutoff (RID `K10N458F014`); EBI BLAST/InterProScan REST returned "temporarily blocked"; CDD batch was reCAPTCHA-blocked. Precomputed InterPro, RCSB metadata, GenBank records and local Biopython alignments were used instead.

---

## 6. Data and code availability

- This package — GitHub [jacobach5025-blip/karl1-306-mini-intein-audit](https://github.com/jacobach5025-blip/karl1-306-mini-intein-audit) (Release `v1.0.0`) · Zenodo record [25675977](https://zenodo.org/records/25675977) (v1.0.0 Version DOI [10.5281/zenodo.25675977](https://doi.org/10.5281/zenodo.25675977); Concept DOI [10.5281/zenodo.25675976](https://doi.org/10.5281/zenodo.25675976)) · local copy `publish/karl1-306-mini-intein-audit/` — contains: `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE` (MIT), `LICENSE-DATA` (CC BY 4.0), `terms_of_use.md`, `inputs/`, `scripts/`, `results/`, `figures/`.
- **Inputs** (`inputs/`): 4 AF3 job-request JSONs (seeds 30601–30604), `KARL1_intein306_sequences_verified.fasta` (11 sequences), `KARL1_intein306_sequence_metadata.json` (lengths, SHA-256, checks), `README_inputs.md`.
- **Results** (`results/`): `af3_20model_table.csv` and `.json` (20 rows + 5×5 Kabsch matrices + per-residue deviation), `af3_summary.json` (per-run ranges, paired deltas, catalytic collapse), `verified_numbers.json` (SHA-256 of the two tables + job checks), `phase1_survey_summary.json`, `phase1_locus_verification.json`.
- **Raw AF3 outputs are not redistributed** (AlphaFold Server Output Terms of Use); the analysis script points to `../../../research/intein-306` by default (`--af3-root` to override).
- **Reproduction.**
  ```bash
  cd publish/karl1-306-mini-intein-audit
  python3 scripts/00_verify_phase1_locus.py
  python3 scripts/01_analyze_af3_20models.py
  python3 scripts/02_make_fig1_af3_benchmark.py
  python3 scripts/03_make_fig2_locus_and_survey.py
  python3 scripts/04_make_fig3_catalytic_geometry_rmsd.py
  python3 scripts/05_build_ko_pdf.py
  ```

---

## 7. References

1. Anthropic. *Claude Conjectures — Conjecture #306: Split inteins in some phage ribonucleotide reductases may have N-terminal fragments of only 12 residues.* Version 1, 17 December 2026, status conjecture/Open. <https://conjectures.claude.com/genome-gazing/306> (content_sha256 `4f33d889…c633c`).
2. Burton, A.J., Haugbro, M., Parisi, E. & Muir, T.W. Live-cell protein engineering with an ultra-short split intein. *Proc. Natl. Acad. Sci. USA* **117**, 12041–12049 (2020). doi:10.1073/pnas.2003613117. PDB 6VGV (1.65 Å) / 6VGW (1.51 Å), VidaL intein, 145 residues.
3. Pasch, P. et al. *Chem. Sci.* (2023) — PolB16_OarG intein with a 15-aa N-intein; PDB 8CPN (1.85 Å) / 8CPO (2.60 Å).
4. Sohail. *Agentic Multimodal Triage…* Zenodo, 2026-12-23. doi:10.5281/zenodo.25577643 (prioritisation triage; author states "not evidence for or against any conjecture").
5. Jansen, C. et al. *Acinetobacter* phage KARL-1 genome. *Sci. Rep.* (2018) — GenBank `MH713599.1` / RefSeq `NC_049441.1` (166,560 bp; 253 ORFs).
6. Lin, T.-Y. et al. (2013) — engineered 10–12-residue S1 split inteins (as cited in [1], ref. 5).
7. Crona, M. et al. Split NrdA halves that assemble without splicing. *Nucleic Acids Res.* (2010) (as cited in [1], ref. 8).
8. Dassa, B. et al. (2009) — split intein with a free-standing nuclease (as cited in [1], ref. 9).
9. PDB 6QAZ — crystal structure of the gp41-1 intein (1.02 Å, 125 aa); used for the catalytic-residue alignment.
10. PDB 7CFV — solution NMR structure of the *Spirulina platensis* DnaX mini-intein (137 aa); PDB 4QFQ — Npu DnaE split intein (2.04 Å).
11. *Acinetobacter* phage PA5oct, GenBank `NC_071039.1` (286,783 bp); proteins `YP_010678938.1`, `YP_010678939.1`, `YP_010678940.1` (17-aa N-intein UvsX-like split recombinase; Phase 1 context).
12. UniParc `UPI0014632733`, `UPI00146465E2`; historical UniProt entries `A0A6J5L144`, `A0A6J5NUF0` (inactive; uncultured Caudovirales phage; Phase 1 context).
13. Google DeepMind / Isomorphic Labs. AlphaFold Server Output Terms of Use. <https://alphafoldserver.com/output-terms> (included as `terms_of_use.md`).
14. InterPro precomputed records `A0A385IIF8` (frag2; Hint `cd00081`, `IPR030934`) and `A0A385IIG2` (frag1; no Hint hit).

---

## Appendix A. Per-model AF3 table (20 models)

**Table A1.** Recomputed metrics for all 20 models (`results/af3_20model_table.csv`). N12 = C-intein(130) + N12 peptide (seed 30601); SCR = + scramble12 (30602); FUSED = N12+C130 142 aa (30603); VIDAL = VidaL C123 + N16 (30604). Distances in Å; pLDDT = Cα mean; "contacts" = peptide residues ≤4.5 Å from the C-intein; "HB" = peptide–C-intein backbone N/O pairs ≤3.5 Å; "β" = β-extended interior residues; "RMSD (m0)" = within-run 142-Cα (139 for VIDAL) Kabsch RMSD to model 0; "RMSD (F0)" = 142-Cα Kabsch RMSD to FUSED model 0.

| Run | m | ipTM | pTM | PAE min | Peptide pLDDT | Cα–Asp | Sγ–His | Cα–Asn | Contacts | HB | β | RMSD (m0) | RMSD (F0) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| N12 | 0 | 0.95 | 0.93 | 0.80 | 98.72 | 4.68 | 6.15 | 7.80 | 12 | 17 | 8/10 | 0.000 | 0.620 |
| N12 | 1 | 0.94 | 0.92 | 0.80 | 98.74 | 4.66 | 6.12 | 7.78 | 12 | 17 | 8/10 | 0.117 | 0.588 |
| N12 | 2 | 0.94 | 0.92 | 0.80 | 98.72 | 4.76 | 6.02 | 7.82 | 12 | 17 | 8/10 | 0.180 | 0.622 |
| N12 | 3 | 0.94 | 0.92 | 0.80 | 98.71 | 4.71 | 6.13 | 7.80 | 12 | 18 | 8/10 | 0.158 | 0.599 |
| N12 | 4 | 0.94 | 0.92 | 0.80 | 98.70 | 4.65 | 6.04 | 7.80 | 12 | 18 | 8/10 | 0.124 | 0.591 |
| SCR | 0 | 0.77 | 0.88 | 1.91 | 83.60 | 11.99 | 15.16 | 13.76 | 10 | 16 | 7/10 | 0.000 | — |
| SCR | 1 | 0.77 | 0.89 | 1.69 | 84.20 | 12.02 | 15.11 | 14.30 | 11 | 16 | 7/10 | 0.250 | — |
| SCR | 2 | 0.77 | 0.88 | 1.75 | 83.00 | 11.93 | 15.12 | 14.22 | 11 | 16 | 7/10 | 0.234 | — |
| SCR | 3 | 0.74 | 0.88 | 2.14 | 81.40 | 12.03 | 15.07 | 13.70 | 11 | 15 | 7/10 | 0.243 | — |
| SCR | 4 | 0.74 | 0.87 | 2.21 | 80.59 | 12.12 | 15.11 | 13.87 | 10 | 15 | 7/10 | 0.210 | — |
| FUSED | 0 | — | 0.93 | — (0.76 w) | 96.48 | 4.78 | 5.85 | 7.81 | — | — | 8/10 | 0.000 | 0.620 |
| FUSED | 1 | — | 0.92 | — (0.76 w) | 96.26 | 4.77 | 5.88 | 7.75 | — | — | 8/10 | 0.067 | 0.610 |
| FUSED | 2 | — | 0.92 | — (0.76 w) | 96.42 | 4.84 | 5.83 | 7.63 | — | — | 8/10 | 0.100 | 0.631 |
| FUSED | 3 | — | 0.92 | — (0.76 w) | 96.47 | 4.59 | 5.86 | 7.45 | — | — | 8/10 | 0.110 | 0.635 |
| FUSED | 4 | — | 0.92 | — (0.76 w) | 96.36 | 4.68 | 5.61 | 7.63 | — | — | 8/10 | 0.106 | 0.621 |
| VIDAL | 0 | 0.93 | 0.93 | 0.79 | 97.24 | 4.75 | 6.06 | 7.05 | 15 | 22 | 12/14 | 0.000 | — |
| VIDAL | 1 | 0.93 | 0.93 | 0.79 | 97.19 | 4.83 | 5.97 | 7.07 | 15 | 22 | 12/14 | 0.117 | — |
| VIDAL | 2 | 0.93 | 0.92 | 0.80 | 97.21 | 4.83 | 6.01 | 6.78 | 15 | 23 | 12/14 | 0.150 | — |
| VIDAL | 3 | 0.93 | 0.92 | 0.79 | 97.21 | 4.94 | 6.20 | 7.31 | 15 | 22 | 12/14 | 0.111 | — |
| VIDAL | 4 | 0.93 | 0.92 | 0.80 | 97.20 | 4.89 | 6.26 | 7.32 | 15 | 23 | 12/14 | 0.167 | — |

## Appendix B. Claim-by-claim verdict

**Table B1.** Verdict of each conjecture claim from the tests in this package.

| Claim [1] | What this package tested | Result | Verdict |
| --- | --- | --- | --- |
| C1: two-gene split NrdA with 879-nt gap, Cys1 → His–Asn → +1 Cys | GenBank coordinate arithmetic, InterPro, gp41-1 alignment | 879-nt gap; 12-aa N-intein `CLTPDTKVEILV` Cys1; C-intein `M1…H129-N130`; +1 Cys131; Hint `cd00081`, catalytic mapping 1:1 | **confirmed** |
| C2: four SRA relative assemblies share the N-intein | not checked | SRA runs not reanalysed | **[미확인]** |
| C3: exactly 1,308 nt in-frame insertion; shorter than natural 15 aa | 1,308 nt recomputed; literature list | 1,308 nt = 36+3+879+390, error 0; natural minimum 15 aa (PolB16) / 16 aa (VidaL) | **confirmed** (arithmetic); 12 < 15 |
| C4: 195 groups, 188/195 Cys1, 51 synonymous Cys1 substitutions | not reproducible; 73-genome survey as alternative | 73 cultured phages: 60/60 motif-positive genomes have +1 Cys; only 1 split (KARL-1); 195-group statistics | **[미확인]**; +1 Cys supported in 60/60 |
| C5: dN/dS 0.13 (C-intein), 0.15 (N-intein), no intact nrdA in 58 contigs | not reproducible | 59/73 cultured genomes have intact NrdA | **[미확인]**; cultured-phage direction not tested |
| C6: 8 raw reads support the split; second NrdA locus | not reproducible | — | **[미확인]** |
| Conjecture open question: does a 12-aa N-intein fold/bind/splice? | AF3 4-run, 20-model benchmark | N12 docked as β-strand (ipTM 0.94–0.95; 0.620 Å to fused; catalytic distances 4.65–6.15 / 7.78–7.82 Å); scramble also docks (ipTM 0.74–0.77) but catalytic geometry collapses 6–9 Å | **structurally plausible**; catalysis/splicing **untested** |

---

*All statements above refer to the public package `jacobach5025-blip/karl1-306-mini-intein-audit` (v1.0.0; Zenodo v1.0.0 Version DOI 10.5281/zenodo.25675977; Concept DOI 10.5281/zenodo.25675976; 업데이트: 2026-12-27 13:32 KST).*
