import json
from pathlib import Path
from ask import answer_question

def main():
    qa_path = Path('eval/qa_set.json')
    items = json.loads(qa_path.read_text(encoding='utf-8'))
    checked = 0
    passed = 0
    for i, item in enumerate(items, 1):
        q = item.get('question') or item.get('q') or str(item)
        res = answer_question(q)
        expected = item.get('answerable')
        status = 'UNCHECKED'
        if isinstance(expected, bool):
            checked += 1
            ok = (res['answerable'] == expected) and (bool(res['citations']) == expected)
            passed += int(ok)
            status = 'PASS' if ok else 'FAIL'
        print(str(i) + '. [' + status + '] ' + q)
        print('   Answerable:', res['answerable'], '| Citations:', res['citations'])
        print('   Answer:', res['answer'][:140])
    if checked:
        pct = round((passed / checked) * 100, 1)
        print('Summary: ' + str(passed) + '/' + str(checked) + ' passed (' + str(pct) + '%)')

if __name__ == '__main__': main()
