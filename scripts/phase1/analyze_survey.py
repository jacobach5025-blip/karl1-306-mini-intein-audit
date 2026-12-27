#!/usr/bin/env python3
"""#306 KARL-1 NrdA insertion-site survey over large Acinetobacter phage genomes (GenBank, 2026-12-27)."""
import glob, json, os, collections
from Bio import SeqIO, Align
from Bio.Align import substitution_matrices

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
recs = {}
for fn in sorted(glob.glob(os.path.join(ROOT, 'data/phage_survey/gb_*.gb'))):
    for rec in SeqIO.parse(fn, 'genbank'):
        recs[rec.name] = rec

karl = SeqIO.read(os.path.join(ROOT, 'data/NC_049441.gb'), 'genbank')
P = {f.qualifiers['protein_id'][0]: f.qualifiers['translation'][0]
     for f in karl.features if f.type == 'CDS' and f.qualifiers.get('protein_id')}

intact, split, ctx = [], [], collections.Counter()
for name, rec in recs.items():
    for f in rec.features:
        if f.type != 'CDS':
            continue
        p = f.qualifiers.get('translation', [''])[0]
        i = p.find('CSQGGIRK')
        if i >= 0:
            ctx[p[i-5:i+15]] += 1
            if name == 'MH713599':
                split.append((name, f.qualifiers.get('protein_id', [''])[0], len(p)))
            else:
                intact.append((name, f.qualifiers.get('protein_id', [''])[0], len(p)))

out = {
    'genomes_total': len(recs),
    'genomes_with_insertion_site_motif_CSQGGIRK': len(set(x[0] for x in intact) | set(x[0] for x in split)),
    'intact': len(intact),
    'intact_lengths': dict(collections.Counter(x[2] for x in intact)),
    'split': split,
    'context_counts': ctx.most_common(),
    'plus1_residue': dict(collections.Counter(k[5] for k in ctx.elements())),
}
os.makedirs(os.path.join(ROOT, 'results'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, 'results/survey_summary.json'), 'w'), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
