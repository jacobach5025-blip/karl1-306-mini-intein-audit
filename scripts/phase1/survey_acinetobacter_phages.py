#!/usr/bin/env python3
"""Survey GenBank Acinetobacter phage complete genomes for split nrdA / NrdA intein."""
import requests, time, json, re, sys, os
from Bio import SeqIO

BASE='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
PAR={'tool':'intein306','email':'gilboda.research@example.com'}

def esearch(term, retmax=600, db='nuccore'):
    r=requests.get(BASE+'esearch.fcgi', params={**PAR,'db':db,'term':term,'retmax':retmax,'retmode':'json'})
    j=r.json().get('esearchresult',{})
    return int(j.get('count',0)), j.get('idlist',[])

def esummary(ids):
    r=requests.get(BASE+'esummary.fcgi', params={**PAR,'db':'nuccore','id':','.join(ids),'retmode':'json'})
    return r.json().get('result',{})

def efetch_gb(ids, outfile):
    r=requests.post(BASE+'efetch.fcgi', data={**PAR,'db':'nuccore','id':','.join(ids),'rettype':'gbwithparts','retmode':'text'})
    with open(outfile,'w') as fh: fh.write(r.text)
    return r.text

if __name__=='__main__':
    os.makedirs('data/phage_survey', exist_ok=True)
    count, ids = esearch('"Acinetobacter phage"[Title] AND "complete genome"[Title]', 600)
    print('total', count, len(ids), flush=True)
    meta={}
    for i in range(0,len(ids),100):
        s=esummary(ids[i:i+100]); time.sleep(1)
        for u in s.get('uids',[]):
            d=s[u]; meta[d['accessionversion']]={'uid':u,'len':d['slen'],'title':d['title'],'acc':d['accessionversion']}
    json.dump(meta, open('data/phage_survey/acinetobacter_phage_meta.json','w'), indent=1)
    big=[k for k,v in meta.items() if v['len']>=120000]
    print('genomes >=120kb:', len(big))
    # fetch GenBank in batches of 8
    for i in range(0,len(big),8):
        batch=big[i:i+8]
        fn=f'data/phage_survey/acinetobacter_big_{i//8:02d}.gb'
        if os.path.exists(fn) and os.path.getsize(fn)>1000: continue
        efetch_gb(batch, fn); time.sleep(1)
        print('fetched', fn, batch[:3], flush=True)
