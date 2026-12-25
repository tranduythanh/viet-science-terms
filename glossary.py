"""Offline, read-only access to the public terminology proposals."""
import argparse
import json
import re
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parent / 'docs' / 'terms.json'

def normalize(value):
    return unicodedata.normalize('NFC', value).casefold().strip()

def load():
    return json.loads(DATA.read_text(encoding='utf-8'))

def labels(term):
    return [term['id'], term['english'], term['vietnamese'], *term['alternatives'], *term.get('search_aliases', [])]

def lookup(query):
    q = normalize(query)
    return [t for t in load() if q and q in map(normalize, labels(t))]

def search(query):
    q = normalize(query)
    return [t for t in load() if q and q in normalize(' '.join(labels(t) + [t['domain']]))]

def check(text):
    normalized = normalize(text)
    findings = []
    for t in load():
        for alias in t['alternatives']:
            a = normalize(alias)
            if a == normalize(t['vietnamese']):
                continue
            # Advisory only: even if an alternate matches, context may warrant it.
            if re.search(r'(?<!\w)' + re.escape(a) + r'(?!\w)', normalized):
                findings.append(dict(id=t['id'], found=alias, suggested=t['vietnamese'], status=t['status'], note='Review context; alternate may be valid. Do not automatically replace.'))
    return findings

def main():
    p = argparse.ArgumentParser()
    p.add_argument('action', choices=('lookup','search','check'))
    p.add_argument('value')
    a = p.parse_args()
    result = check(Path(a.value).read_text(encoding='utf-8')) if a.action == 'check' else globals()[a.action](a.value)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
