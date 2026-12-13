import unittest
from mcp_transcript_count_closure import run
fixture = {'pages': [{'names': ['a', 'b'], 'reported_total': 3}, {'names': ['b'], 'reported_total': 3}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'observed_unique': 2, 'reported_totals': [3], 'duplicate_names': ['b'], 'matching_declared_total': False})
    
    def test_conflicting_declared_totals_remain_unknown(self):
        r=run({"pages":[{"names":[],"reported_total":0},{"names":[],"reported_total":1}]})
        self.assertIsNone(r["matching_declared_total"])
