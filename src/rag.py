from pathlib import Path
import re
ROOT=Path(__file__).resolve().parents[1]

def documents():
    return [{'source':p.name,'text':p.read_text(encoding='utf-8')} for p in sorted((ROOT/'documents').glob('*.txt'))]

def retrieve(query,k=3):
    # Lightweight offline retrieval so demo works without an API key/model download.
    q=set(re.findall(r'[a-z0-9]+',query.lower()))
    scored=[]
    for d in documents():
        words=set(re.findall(r'[a-z0-9]+',d['text'].lower()))
        score=len(q & words)/(len(q)+1e-9)
        scored.append((score,d))
    return [d for _,d in sorted(scored,key=lambda z:z[0],reverse=True)[:k]]

def answer(query):
    hits=retrieve(query)
    evidence=' '.join(h['text'].split('\n')[-1] for h in hits)
    return {'answer':f'Based on the retrieved historical estimating notes: {evidence}', 'sources':[h['source'] for h in hits]}
