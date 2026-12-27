# #306 KARL-1 12-aa N-intein — 검증된 서열 · AlphaFold Server(AF3) 입력

> **업데이트: 2026-12-27 12:25 KST**
> 모든 서열은 공개 원자료(RefSeq `NC_049441.1` / GenBank `MH713599.1`, PDB `6VGV`)에서 직접 추출·검증한 것입니다. **AF3는 아직 제출하지 않았습니다** (로컬 파일만 준비).
> 재생성: `cd research/intein-306 && python3 scripts/make_inputs.py`

## 1. 파일 목록

| 파일 | 내용 |
| --- | --- |
| `KARL1_intein306_sequences_verified.fasta` | 검증 서열 11종 (전체 단편·N12·스크램블·C-intein·융합체·extein·스플라이싱 산물·VidaL 양성 대조) |
| `KARL1_intein306_sequence_metadata.json` | 길이 · SHA-256 · 1-based 좌표 · 체크 결과 |
| `af3_karl1_Cintein_N12_complex.json` | **본실험**: C-intein(130 aa) + 자연 12-aa N-intein 펩타이드 (142 잔기, 2 chain) |
| `af3_karl1_Cintein_scramble12_complex.json` | **음성 대조**: 같은 C-intein + **조성 동일 스크램블** 12-aa `LLTCVTVIDPEK` (142 잔기) |
| `af3_karl1_intein_fused_N12C_monomer.json` | **참조**: N12–C-intein 융합 단일 사슬 142 aa (자연 intein 서열 그대로) |
| `af3_vidal_Cintein123_N16_poscontrol.json` | **양성 대조**: VidaL C-intein(123 aa) + VidaL N16 펩타이드 `CLPKEAVVQIRLTKKG` (139 잔기) |

AF3 JSON은 AlphaFold Server(alphafoldserver.com) 업로드 형식(`dialect: "alphafoldserver"`, `version: 3`, `proteinChain`, `modelSeeds`, 각 파일 = 작업 1건 리스트). #292·#281 때 쓴 `research/*/inputs/af3_*.json`과 같은 스키마입니다.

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
- 스플라이싱 산물(가상) = `YP_009881478.1[1–286]` + `YP_009881480.1[131–647]` = **803 aa** (완전 핵산 없는 int-act NrdA, 73개 Acinetobacter phage 중 55개가 803 aa).
- `YP_009881479.1`(299 aa)은 frag1 stop을 1 nt, frag2 시작을 20 nt 겹침 — 갭 내부 ORF.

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
2. `Cintein+스크램블`(조성 동일 음성 대조) — 서열 특이성. 스크램블은 N12와 아미노산 조성·분자량(1330.6 Da)·pI(4.37)가 같고 첫 잔기 Cys를 없앰.
3. `융합체 N12-C-intein`(참조) — 펩타이드 도킹과 무관하게, 142-aa 전체 서열이 HINT fold(β-시트 완성)로 접히는지 확인.
4. `VidaL C123+N16`(양성 대조) — 실제로 자연에 존재하는 초단 N-intein(16 aa) 쌍. **AF3가 짧은 펩타이드(12–16 aa)를 β-strand로 도킹시킬 수 있는지**를 같은 조건에서 검정해, 음성 결과 해석의 기준을 제공.

> ⚠️ 12-aa 펩타이드는 AF3 도킹 민감도가 낮을 수 있어(§본문 한계), **음성(붙지 않음) 결과만으로 가설을 반증하면 안 됩니다**. 양성 대조(VidaL)와 스크램블 대조를 함께 읽어야 함.

## 5. AF3 제출 안내 (아직 미제출)

1. https://alphafoldserver.com 로그인.
2. JSON 업로드 순서 권장: ① `af3_karl1_Cintein_N12_complex` ② `af3_karl1_Cintein_scramble12_complex` ③ `af3_vidal_Cintein123_N16_poscontrol` ④ `af3_karl1_intein_fused_N12C_monomer`.
3. 결과 ZIP이 오면 `research/intein-306/af3/<job_name>/`에 풀어 달라고 하면 됩니다(작업당 모델 5개).
4. 잔기 수 142/142/139/142 — AlphaFold Server 한도 이내, 리간드·이온 없음.

## 6. 결과 해석할 때 볼 것 (Phase 2 체크리스트)

- N12 펩타이드가 C-intein의 β-시트 가장자리에서 **β-strand**를 이루며 H-bond(주쇄)를 만드는가.
- Cys1의 Sγ가 His60/Asp107 촉매 자리 근처에 오는가(또는 +1 Cys131과 연속).
- PAE(inter-chain) 낮음, ipTM·pLDDT(특히 N12) 상승 여부.
- 스크램블 대조에서는 같은 β-strand/접촉이 사라지는가(특이성).
- 양성 대조 VidaL: N16 + C123에서 6VGV와 유사한 β-strand 완성(topology)이 나오는가.
- **음성일 경우**: AF3의 짧은 펩타이드 한계인지 실제 비결합인지 구분 불가 → 실험(co-expression, splice-junction peptide MS) 또는 고차 구조 방법론 필요.
