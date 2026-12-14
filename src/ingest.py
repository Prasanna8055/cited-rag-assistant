import json
from pathlib import Path
from pypdf import PdfReader

def load_documents(raw_dir: Path):
    docs = []
    for p in sorted(raw_dir.rglob('*')):
        if not p.is_file(): continue
        if p.suffix.lower() == '.md':
            docs.append({'source': p.name, 'page': None, 'text': p.read_text(encoding='utf-8', errors='ignore')})
        elif p.suffix.lower() == '.pdf':
            r = PdfReader(str(p))
            for i, pg in enumerate(r.pages, 1):
                t = pg.extract_text() or ''
                if t.strip(): docs.append({'source': p.name, 'page': i, 'text': t})
    return docs

def chunk_text(text: str, chunk_size: int = 400, overlap: int = 80):
    w = text.split()
    if not w: return []
    step = max(1, chunk_size - overlap)
    out = []
    for s in range(0, len(w), step):
        piece = ' '.join(w[s:s+chunk_size]).strip()
        if piece: out.append(piece)
        if s + chunk_size >= len(w): break
    return out

def main():
    out = Path('data/processed/chunks.json')
    out.parent.mkdir(parents=True, exist_ok=True)
    recs = []
    cid = 0
    for d in load_documents(Path('data/raw')):
        for piece in chunk_text(d['text']):
            cid += 1
            recs.append({'chunk_id': f'c_{cid:04d}', 'source': d['source'], 'page': d['page'], 'text': piece})
    out.write_text(json.dumps(recs, indent=2, ensure_ascii=False), encoding='utf-8')
    print(f'Saved {len(recs)} chunks to {out}')

if __name__ == '__main__': main()

