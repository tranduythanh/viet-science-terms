import unittest
from urllib.parse import urlparse
import glossary

class GlossaryTests(unittest.TestCase):
    def test_data(self):
        data = glossary.load()
        self.assertGreaterEqual(len(data), 20)
        self.assertEqual(len(data), len({t['id'] for t in data}))
        for t in data:
            for k in ('id','english','vietnamese','domain','definition_vi','status','reference','origin'):
                self.assertTrue(t[k], (t['id'], k))
            self.assertIn(t['status'], ('proposed','reviewed','disputed'))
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
