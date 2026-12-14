import json, re
from pathlib import Path
from rank_bm25 import BM25Okapi

def tokenize(text: str) -> list[str]:
    return re.findall(r'[a-z0-9_]+', text.lower())

def retrieve(query: str, chunks_path: Path = Path('data/processed/chunks.json'), top_k: int = 3) -> list[dict]:
    chunks = json.loads(chunks_path.read_text(encoding='utf-8'))
    if not chunks:
        return []
    corpus = [tokenize(c['text']) for c in chunks]
    bm25 = BM25Okapi(corpus)
    scores = bm25.get_scores(tokenize(query))
    ranked = sorted(range(len(chunks)), key=lambda i: scores[i], reverse=True)[:top_k]
    results = []
    for idx in ranked:
        item = dict(chunks[idx])
        item['score'] = round(float(scores[idx]), 4)
        results.append(item)
    return results

if __name__ == '__main__':
    q = 'retrieval augmented generation chunks citations'
    for r in retrieve(q):
        header = str(r['chunk_id']) + ' | ' + str(r['source']) + ' | p.' + str(r['page']) + ' | score=' + str(r['score'])
        print(header)
        print(' ', r['text'][:180])
