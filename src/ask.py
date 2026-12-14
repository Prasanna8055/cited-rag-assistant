import json, re, sys
from pathlib import Path
from retrieve import retrieve, tokenize

STOPWORDS = {'the','a','an','is','are','was','were','to','of','in','for','on','with','and','or','how','why','what','does','do','into'}

def format_citation(chunk: dict) -> str:
    pg = chunk.get('page')
    page_part = 'p.' + str(pg) if pg is not None else 'no page'
    return '[' + str(chunk['chunk_id']) + ' | ' + str(chunk['source']) + ' | ' + page_part + ']'

def has_term_match(q_terms: set[str], chunk_tokens: list[str]) -> bool:
    c_set = set(chunk_tokens)
    for qt in q_terms:
        if qt in c_set:
            return True
        q_stem = qt[:4] if len(qt) >= 4 else qt
        for ct in chunk_tokens:
            c_stem = ct[:4] if len(ct) >= 4 else ct
            if (len(q_stem) >= 4 and q_stem in ct) or (len(c_stem) >= 4 and c_stem in qt):
                return True
    return False

def answer_question(question: str, chunks_path: Path = Path('data/processed/chunks.json'), top_k: int = 3) -> dict:
    q_terms = {t for t in tokenize(question) if t not in STOPWORDS}
    hits = retrieve(question, chunks_path=chunks_path, top_k=top_k)
    relevant = [h for h in hits if has_term_match(q_terms, tokenize(h['text']))]
    if not relevant:
        return {'question': question, 'answerable': False, 'answer': 'Not enough information in the provided documents to answer this question.', 'citations': []}
    citations = [format_citation(h) for h in relevant]
    snippets = ' '.join(h['text'] for h in relevant)
    summary = snippets[:500].strip()
    if len(snippets) > 500:
        summary += '...'
    return {'question': question, 'answerable': True, 'answer': summary, 'citations': citations}

def print_result(res: dict) -> None:
    print('Answerable:', res['answerable'])
    print('Answer:', res['answer'])
    print('Citations:', ', '.join(res['citations']) if res['citations'] else 'None')

if __name__ == '__main__':
    if len(sys.argv) > 1:
        print_result(answer_question(' '.join(sys.argv[1:])))
    else:
        print('Interactive RAG ready. Type a question or type exit to quit.')
        while True:
            q = input('Ask> ').strip()
            if not q:
                continue
            if q.lower() in {'exit', 'quit'}:
                break
            print_result(answer_question(q))
