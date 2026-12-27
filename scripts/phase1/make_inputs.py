#!/usr/bin/env python3
"""#306 KARL-1 short N-intein — build verified FASTA + AlphaFold Server (alphafoldserver v3) JSON inputs.

Inputs : data/NC_049441.gb (RefSeq, GenBank format)
         data/uniprot_*.json, data/uniprot_A0A6J5*.json (context only)
Outputs: inputs/KARL1_intein306_sequences_verified.fasta
         inputs/KARL1_intein306_sequence_metadata.json
         inputs/af3_*.json  (4 files)
Run    : cd research/intein-306 && python3 scripts/make_inputs.py
"""
import hashlib, json, random, collections, os, sys
from Bio import SeqIO

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
OUT = os.path.join(ROOT, 'inputs')
os.makedirs(OUT, exist_ok=True)

rec = SeqIO.read(os.path.join(DATA, 'NC_049441.gb'), 'genbank')
cds = {f.qualifiers['protein_id'][0]: f for f in rec.features
       if f.type == 'CDS' and f.qualifiers.get('protein_id')}
P1 = cds['YP_009881478.1'].qualifiers['translation'][0]   # 298 aa (286 N-extein + 12-aa N-intein)
P2 = cds['YP_009881480.1'].qualifiers['translation'][0]   # 647 aa (130-aa C-intein + 517 C-extein)
assert len(P1) == 298 and len(P2) == 647

N12 = P1[-12:]            # CLTPDTKVEILV
NEX = P1[:-12]            # 286 aa
CIN = P2[:130]            # 130 aa, starts with the gene-2 ATG (Met1), ends with His-Asn130
CEX = P2[130:]            # 517 aa, starts with Cys (+1 residue)
assert len(N12) == 12 and len(CIN) == 130 and len(CEX) == 517
assert N12[0] == 'C' and CIN[-2:] == 'HN' and CEX[0] == 'C'

# ---- composition-identical scramble of N12 (fixed seed, no Cys at position 1) ----
def scramble(seq, seed=306):
    rng = random.Random(seed)
    comp = collections.Counter(seq)
    for _ in range(100000):
        l = list(seq); rng.shuffle(l); s = ''.join(l)
        if s[0] != 'C' and 'CC' not in s and s != seq:
            assert collections.Counter(s) == comp
            return s
    raise RuntimeError
SCR = scramble(N12)
FUSED = N12 + CIN         # 142 aa fused intein (reference fold construct)

# ---- VidaL positive control (PDB 6VGV, native residues restored: C4, N142) ----
VG = ('ESGALPKEAVVQIRLTKKGMIEEKKVTVQELRELYLSGEYTIEIDTPDGYQTIGKWFDKGVLSMVRVATATYETVCA'
      'FNHMIQLADNTWVQACELDVGVDIQTAAGIQPVMLVEDTSDAECYDFEVMHPNHRYYGDGIVSHASGK')
assert len(VG) == 145 and VG[:3] == 'ESG' and VG[141] == 'A'   # 6VGV has C4A + N142A mutations
VID_N = 'C' + VG[4:19]                 # native Cys1 restored -> CLPKEAVVQIRLTKKG (16 aa)
assert VID_N == 'CLPKEAVVQIRLTKKG'
VID_C = VG[19:141] + 'N'               # native Asn123 restored -> 123 aa C-intein (ends ...VSHN)
assert len(VID_C) == 123 and VID_C[-4:] == 'VSHN' and VID_C[0] == 'M'

def sha(s):
    return hashlib.sha256(s.encode()).hexdigest()

seqs = [
    ('KARL1_NrdA_frag1_YP_009881478.1_298aa', P1,
     'YP_009881478.1 | NC_049441 40953..41849 | 286-aa N-extein + 12-aa N-intein'),
    ('KARL1_NrdA_frag2_YP_009881480.1_647aa', P2,
     'YP_009881480.1 | NC_049441 42729..44672 | 130-aa C-intein + 517-aa C-extein'),
    ('KARL1_N_intein_12aa', N12,
     'YP_009881478.1 287-298 | starts Cys1; ends Val12; predicted N-intein'),
    ('KARL1_N_intein_12aa_scramble', SCR,
     'composition-matched shuffle of the 12-aa N-intein (seed 306; control)'),
    ('KARL1_C_intein_130aa', CIN,
     'YP_009881480.1 1-130 | starts Met1 (gene-2 ATG), ends His129-Asn130; block G HN'),
    ('KARL1_intein_fused_N12_C_142aa', FUSED,
     '12-aa N-intein + 130-aa C-intein in one chain (fused reference construct)'),
    ('KARL1_N_extein_286aa', NEX, 'YP_009881478.1 1-286 | ends ...KNAAVHS'),
    ('KARL1_C_extein_517aa', CEX, 'YP_009881480.1 131-647 | starts Cys(+1)SerGln...'),
    ('KARL1_NrdA_spliced_803aa', NEX + CEX,
     'N-extein + C-extein after trans-splicing (803 aa; 796/803 identical to intact homologs)'),
    ('VidaL_N_intein_16aa', VID_N,
     'VidaL N16 | PDB 6VGV positions 4-19, native Cys1 restored | positive control'),
    ('VidaL_C_intein_123aa', VID_C,
     'VidaL C123 | PDB 6VGV positions 20-142, native Asn123 restored | positive control'),
]

with open(os.path.join(OUT, 'KARL1_intein306_sequences_verified.fasta'), 'w') as fh:
    for name, s, note in seqs:
        fh.write(f'>{name} len={len(s)} | {note}\n')
        for i in range(0, len(s), 60):
            fh.write(s[i:i+60] + '\n')

def chain(s):
    return {'proteinChain': {'sequence': s, 'count': 1, 'useStructureTemplate': True}}

def job(name, seq_list, seed):
    return [{'name': name, 'modelSeeds': [str(seed)], 'sequences': [chain(s) for s in seq_list],
             'dialect': 'alphafoldserver', 'version': 3}]

jobs = {
    'af3_karl1_Cintein_N12_complex.json': (
        job('KARL1_Cintein130__N12peptide', [CIN, N12], 30601),
        'MAIN: C-intein (130 aa) + native 12-aa N-intein peptide (CLTPDTKVEILV)  [142 res]'),
    'af3_karl1_Cintein_scramble12_complex.json': (
        job('KARL1_Cintein130__N12scramble', [CIN, SCR], 30602),
        f'CONTROL: same C-intein + composition-identical scramble {SCR}  [142 res]'),
    'af3_karl1_intein_fused_N12C_monomer.json': (
        job('KARL1_intein_fused_142aa', [FUSED], 30603),
        'REFERENCE: fused N12-C-intein single chain (natural 142-aa intein sequence)  [142 res]'),
    'af3_vidal_Cintein123_N16_poscontrol.json': (
        job('VidaL_Cintein123__N16peptide', [VID_C, VID_N], 30604),
        'POSITIVE CONTROL: VidaL C-intein (123 aa) + VidaL N16 peptide (16 aa)  [139 res]'),
}
for fn, (obj, note) in jobs.items():
    with open(os.path.join(OUT, fn), 'w') as fh:
        json.dump(obj, fh, indent=1, ensure_ascii=False)

meta = {
    'updated': '2026-12-27 KST',
    'source': 'RefSeq NC_049441.1 / GenBank MH713599.1 (Acinetobacter phage KARL-1, 166,560 bp)',
    'coordinates_1based': {
        'CDS_frag1_YP_009881478.1': '40953..41849 (+), 897 nt = 298 aa + stop TAA',
        'N_intein_12aa': '41811..41846 (36 nt) = codons 287-298 of YP_009881478.1',
        'stop_codon_frag1': '41847..41849 (TAA)',
        'gap_nt': '41850..42728 (879 nt)',
        'gap_ORF_YP_009881479.1': '41849..42748 (+), 900 nt, 299 aa, DUF7487 (PF24308); overlaps stop by 1 nt and frag2 by 20 nt',
        'CDS_frag2_YP_009881480.1': '42729..44672 (+), 1944 nt = 647 aa + stop TAA',
        'C_intein_130aa': '42729..43118 (390 nt) = codons 1-130 of YP_009881480.1',
        'plus1_codon': '43119..43121 (TGT, Cys) = codon 131 of YP_009881480.1',
        'insertion_total_nt': '41811..43118 = 1308 nt (36 + 3 + 879 + 390) = 436 codons',
    },
    'sequences': {name: {'length': len(s), 'sha256': sha(s)} for name, s, _ in seqs},
    'checks': {
        'N12': N12, 'N12_starts_C': N12[0] == 'C', 'N12_has_His': 'H' in N12,
        'C_intein_len': len(CIN), 'C_intein_ends_HN': CIN[-2:] == 'HN',
        'plus1_residue': CEX[0], 'spliced_len': len(NEX) + len(CEX),
        'scramble': SCR, 'scramble_composition_equal': collections.Counter(SCR) == collections.Counter(N12),
        'VidaL_N16': VID_N, 'VidaL_C123': len(VID_C), 'VidaL_C_ends_HN': VID_C[-2:] == 'HN',
    },
}
with open(os.path.join(OUT, 'KARL1_intein306_sequence_metadata.json'), 'w') as fh:
    json.dump(meta, fh, indent=1, ensure_ascii=False)

print('N12      :', N12, len(N12))
print('SCRAMBLE :', SCR, len(SCR))
print('C-intein :', len(CIN), CIN[:25], '...', CIN[-15:])
print('+1       :', CEX[0], CEX[:15])
print('FUSED    :', len(FUSED))
print('VidaL N16:', VID_N, ' C123:', len(VID_C), VID_C[-8:])
print('wrote', len(jobs), 'AF3 JSON + FASTA + metadata to', OUT)
