import unittest
from urllib.parse import urlparse
import glossary

class GlossaryTests(unittest.TestCase):
    def test_data(self):
        data = glossary.load()
        self.assertGreaterEqual(len(data), 20)
        self.assertEqual(len(data), len({t['id'] for t in data}))
        for t in data:
            for k in ('id','english','vietnamese','domain','status','reference','origin'):
                self.assertTrue(t[k], (t['id'], k))
            self.assertIn(t['status'], ('proposed','reviewed','disputed'))
            if t['origin']!='dlbookvn-label': self.assertTrue(t['definition_vi'])
            else: self.assertIsNone(t['definition_vi'])
            self.assertEqual(urlparse(t['reference']).scheme, 'https')
            if t['status']=='reviewed':
                self.assertTrue(t['review'])
    def test_lookup(self):
        self.assertEqual(glossary.lookup('STANDARD DEVIATION')[0]['vietnamese'], 'độ lệch chuẩn')
        self.assertEqual(glossary.lookup('giá trị phân vị')[0]['id'], 'quantile')
        self.assertEqual(glossary.lookup('mức phân vị')[0]['id'], 'quantile-level')
        self.assertEqual(glossary.lookup(''), [])
    def test_search(self):
        self.assertGreaterEqual(len(glossary.search('phân phối')), 6)
    def test_advice(self):
        self.assertEqual(glossary.check('Một giá trị ngoại lai.')[0]['suggested'], 'điểm dị biệt')
        self.assertFalse(glossary.check('Không có thuật ngữ cần rà.'))
        self.assertFalse(any(t['found']=='CDF' for t in glossary.check('ECDF')))

class ProvenanceTests(unittest.TestCase):
    def test_historical_references(self):
        rows=glossary.load()
        historical=[t for t in rows if 'historical_reference' in t]
        self.assertEqual(len(historical),32)
        for t in historical:
            h=t['historical_reference']
            self.assertEqual(h['source_id'],'math-en-vi-1976')
            self.assertTrue(1 <= h['pdf_page'] <= 451)
            self.assertEqual(h['rights'],'reference-only')
            self.assertIn(h['relation'], ('corroborated','historical-usage-differs'))
            self.assertTrue(h['catalogue'].startswith('https://'))
    def test_sense(self):
        self.assertEqual(glossary.lookup('divergence')[0]['id'],'divergence-sequence')
        self.assertEqual(glossary.lookup('matrix')[0]['vietnamese'],'ma trận')

    def test_usage_references(self):
        data=glossary.load()
        entries=[t for t in data if t.get('usage_reference')]
        self.assertGreaterEqual(len(entries), 90)
        for t in entries:
            u=t['usage_reference']
            self.assertIn(u['source_id'], ('personal-blog','dlbookvn-glossary'))
            self.assertEqual(u['rights'], 'reference-only')
            self.assertEqual(t['origin'], 'original-editorial')
            self.assertTrue(u['url'].startswith('https://'))
        self.assertEqual(glossary.lookup('gradient descent')[0]['vietnamese'], 'trượt gradient')
        self.assertEqual(glossary.lookup('Gröbner basis')[0]['vietnamese'], 'cơ sở Gröbner')

    def test_dlbookvn_complete(self):
        rows=glossary.load()
        ds=[t for t in rows if t.get('dlbookvn_reference')]
        self.assertEqual(len(ds),622)
        self.assertEqual({t['dlbookvn_reference']['index'] for t in ds},set(range(1,623)))
        for t in ds:
            d=t['dlbookvn_reference']
            self.assertEqual(t['reference'],'https://dlbookvn.gitlab.io/glossary/')
            self.assertEqual(d['vietnamese'],t['vietnamese'])
            self.assertTrue(d['english'])
            self.assertTrue(d['key'])
            self.assertIn(t,glossary.lookup(d['english']))
        self.assertTrue(any(t['vietnamese']=='phát tán' for t in glossary.lookup('broadcasting')))
        self.assertTrue(any(t['vietnamese']=='khoảng cách Levenshtein' for t in glossary.lookup('Levenshtein distance')))
        self.assertTrue(any(t['vietnamese']=='mạng tích chập' for t in glossary.lookup('convolutional neural network')))
