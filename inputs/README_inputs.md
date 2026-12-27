# #306 KARL-1 12-aa N-intein — 검증된 서열 · AlphaFold Server(AF3) 입력

> **업데이트: 2026-12-27 13:20 KST** · Version 1.0.0
> 모든 서열은 공개 원자료(RefSeq `NC_049441.1` / GenBank `MH713599.1`, PDB `6VGV`)에서 직접 추출·검증한 것입니다. **AF3 4건은 실행 완료**(seed 30601–30604; 작업당 5모델, 총 20모델)이며, 이 폴더의 4개 JSON이 제출된 `*_job_request.json`과 이름·seed·서열·길이까지 일치함을 `scripts/01_analyze_af3_20models.py`가 확인합니다(`results/verified_numbers.json → job_checks`).
> Phase 1 제출 전 원본 안내문은 `README_inputs_phase1_original.md`에 보존.
> 재생성: `cd research/intein-306 && python3 scripts/make_inputs.py`

## 1. 파일 목록

| 파일 | 내용 |
| --- | --- |
| `KARL1_intein306_sequences_verified.fasta` | 검증 서열 11종 (전체 단편·N12·스크램블·C-intein·융합체·extein·스플라이싱 산물·VidaL 양성 대조) |
| `KARL1_intein306_sequence_metadata.json` | 길이 · SHA-256 · 1-based 좌표 · 체크 결과 |
| `af3_karl1_Cintein_N12_complex.json` | **본실험**: C-intein(130 aa) + 자연 12-aa N-intein 펩타이드 (142 잔기, 2 chain) — seed 30601 |
| `af3_karl1_Cintein_scramble12_complex.json` | **음성 대조**: 같은 C-intein + **조성 동일 스크램블** 12-aa `LLTCVTVIDPEK` (142 잔기) — seed 30602 |
| `af3_karl1_intein_fused_N12C_monomer.json` | **참조**: N12–C-intein 융합 단일 사슬 142 aa (자연 intein 서열 그대로) — seed 30603 |
| `af3_vidal_Cintein123_N16_poscontrol.json` | **양성 대조**: VidaL C-intein(123 aa) + VidaL N16 펩타이드 `CLPKEAVVQIRLTKKG` (139 잔기) — seed 30604 |

AF3 JSON은 AlphaFold Server(alphafoldserver.com) 업로드 형식(`dialect: "alphafoldserver"`, `version: 3`, `proteinChain`, `modelSeeds`, 각 파일 = 작업 1건 리스트)입니다.

## 2. 핵심 번호 매핑 (1-based, `NC_049441.1`, 166,560 bp)

| 구간 | 좌표 (NC_049441.1) | 길이 | 서열/비고 |
| --- | --- | ---: | --- |
| `YP_009881478.1` CDS (frag1) | 40,953–41,849 (+) | 897 nt = 298 aa + TAA | 286-aa N-extein + **12-aa N-intein** |
| ↳ **N-intein (12 aa)** | **41,811–41,846** | 36 nt | `CLTPDTKVEILV` (codons 287–298), **Cys1 = TGC(41,811–41,813)** |
| ↳ stop codon (frag1) | 41,847–41,849 | 3 nt | `TAA` |
| 갭 (frag1 끝 ~ frag2 시작) | 41,850–42,728 | **879 nt** | 내부 ORF `YP_009881479.1` (41,849–42,748, +, 299 aa, **DUF7487 / PF24308**) |
| `YP_009881480.1` CDS (frag2) | 42,729–44,672 (+) | 1,944 nt = 647 aa + TAA | 130-aa C-intein + 517-aa C-extein |
| ↳ **C-intein (130 aa)** | **42,729–43,118** | 390 nt | `M1` (frag2 ATG) … `H129-N130` |
| ↳ **+1 잔기** | 43,119–43,121 | 3 nt | `TGT` = **Cys131** = 803-aa NrdA의 보존 Cys287 |
| ↳ C-extein (517 aa) | 43,119–44,672 | | `CSQGGIRKGSATCYW…` |
| **삽입 전체 (intein+gab)** | **41,811–43,118** | **1,308 nt** | 36 + 3 + 879 + 390 = 1,308 (436 codon, in-frame) |

- 1,308 nt = 12 codon(N-intein) + stop 1 + gap 293 codon + 130 codon(C-intein) → 삽입은 **NrdA codon 287 앞**에 정확히 in-frame으로 들어가 있음.
- 스플라이싱 산물(가상) = `YP_009881478.1[1–286]` + `YP_009881480.1[131–647]` = **803 aa** (intact 동족체 UYL85993.1과 796/803 = 99.1 % 동일, indel 0).
- `YP_009881479.1`(299 aa)은 frag1 stop을 1 nt, frag2 시작을 20 nt 겹침 — 갭 내부 ORF (뉴클레아제 아님).

## 3. 서열 (FASTA 발췌)

```
N-intein 12 aa      CLTPDTKVEILV                  (Cys1 … Val12; His 없음)
스크램블 12 aa      LLTCVTVIDPEK                  (조성 동일: C1 L2 T2 P1 D1 K1 V2 E1 I1; seed 306)
C-intein 130 aa     MQTKVIEIKDIKVGDMIKSYEDNKVVYKRVTNVWDTVVEHDQQIELVFTNGTTLSCSTDHPIMCLIGDTIAEKLPLELSTYDMVLCDSGITFLDEVKRPTNPIGYIDIEVEDTHVFYAATSGTDMVLTHN
+1 이후 (C-extein)  CSQGGIRKGSATCYWPIWHLECENL…
N-extein 끝 (286)   …RAEGSKIGPGEVKHTGVTPFWKLKNAAVHS
융합 142 aa         CLTPDTKVEILV + C-intein (130 aa)
VidaL N16           CLPKEAVVQIRLTKKG   (PDB 6VGV pos 4–19, native Cys1 복원)
VidaL C-intein 123  MIEEKKVTVQELRELYLSGEYTIEIDTPDGYQTIGKWFDKGVLSMVRVATATYETVCAFNHMIQLADNTWVQACELDVGVDIQTAAGIQPVMLVEDTSDAECYDFEVMHPNHRYYGDGIVSHN
```

VidaL 대조는 PDB `6VGV`(145 aa = `ESG` + intein + `SGK` C-extein; 구조용 C4A·N142A 변이)에서 **native Cys1과 Asn123을 되돌려** 만든 활성 서열입니다(pos 4–19 = 16-aa N-intein, pos 20–142 = 123-aa C-intein, +1 = Ser143).

## 4. 왜 이 4종인가

1. `Cintein+N12`(본실험) — 12-aa 펩타이드가 C-intein의 β-시트에 붙어(β-strand 완성) Cys1이 촉매 자리(His60/Asp107/Thr128-His129-Asn130) 근처로 오는지.
2. `Cintein+스크램블`(조성 동일 음성 대조) — 서열 특이성. 스크램블은 N12와 아미노산 조성·분자량(1330.6 Da)·pI(4.37)가 같고 첫 잔기 Cys를 없앰(Cys가 4번).
3. `융합체 N12-C-intein`(참조) — 펩타이드 도킹과 무관하게, 142-aa 전체 서열이 HINT fold(β-시트 완성)로 접히는지 확인.
4. `VidaL C123+N16`(양성 대조) — 실제로 자연에 존재하는 초단 N-intein(16 aa) 쌍. **AF3가 짧은 펩타이드(12–16 aa)를 β-strand로 도킹시킬 수 있는지**를 같은 조건에서 검정.

> ⚠️ 12-aa 펩타이드는 AF3 도킹 민감도가 낮을 수 있고, 실제로 **스크램블 음성 대조도 ipTM 0.74–0.77로 같은 β-시트 가장자리에 도킹**했습니다. 따라서 ipTM·접촉만으로 특이성을 주장하지 않으며, **촉매 거리의 6–9 Å 붕괴**로만 N12와 분리합니다. **음성(붙지 않음) 결과만으로 가설을 반증하면 안 됩니다.** 양성 대조(VidaL)의 펩타이드 사슬은 AF3가 6VGV를 템플릿으로 사용했음(template_hit_0_chains_b = 6VGV)도 한계로 명기합니다.

## 5. 실행 상태 · 결과

- **실행 완료**: 4 jobs × 5 models = 20 models; seeds 30601(N12) · 30602(scramble) · 30603(fused) · 30604(VidaL).
- 원시 AF3 출력(mmCIF, full_data JSON, PAE, MSA)은 AlphaFold Server Output Terms of Use에 따라 이 패키지에 **재배포하지 않음**; 원본은 `research/intein-306/af3_*`에 로컬 보관.
- 재계산 결과: `results/af3_20model_table.csv/.json`, `results/af3_summary.json`, `results/verified_numbers.json`, `figures/fig1–fig3`.

## 6. 결과 해석 체크리스트 (채워진 값)

- N12 펩타이드가 C-intein β-시트 가장자리에서 β-strand를 이루며 H-bond: **12/12 잔기 접촉(≤4.5 Å), 17–18 골격 H-bond 후보, 8/10 β-extended**.
- Cys1이 His60/Asp107/Asn130 촉매 자리 근처: **Cα–Asp 4.65–4.76 Å, Sγ–His ND1 6.02–6.15 Å, Cα–Asn 7.78–7.82 Å**.
- PAE(inter-chain) 낮음, ipTM·pLDDT 상승: **ipTM 0.94–0.95, PAE min 0.80 Å, N12 pLDDT 98.70–98.74**.
- 스크램블 대조에서 β-strand/접촉 소실?: **소실되지 않음** (ipTM 0.74–0.77, 10–11 접촉, 15–16 H-bond); **촉매 거리만 6–9 Å 붕괴**(11.93–15.16 Å).
- 양성 대조 VidaL: **ipTM 0.93, 4.75–4.94 / 5.97–6.26 / 6.78–7.32 Å** (6VGV 템플릿 사용).
- 융합 참조: **pTM 0.92–0.93, all pLDDT 97.20–97.29; 분리형 m0 vs 융합형 m0 142-Cα Kabsch RMSD 0.620 Å**.
- **in vitro 스플라이싱은 미검증**: 실험(co-expression, splice-junction peptide MS 또는 합성 N12 + C-intein trans-splicing)이 다음 단계.
