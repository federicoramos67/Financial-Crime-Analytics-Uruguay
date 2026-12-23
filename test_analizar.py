import unittest
from analizar import load, analyze, change

class Tests(unittest.TestCase):
    def test_period(self):
        self.assertEqual(len(load()),5)
    def test_totals(self):
        r=analyze(load()); self.assertEqual(r['ros_total_period'],4614); self.assertEqual(r['referrals_total_period'],71)
    def test_changes(self):
        r=analyze(load()); self.assertEqual(r['ros_change_pct'],32.35); self.assertEqual(r['referrals_change_pct'],-63.64)
    def test_officio(self):
        self.assertEqual([r['ros_and_officio']-r['ros_total'] for r in load()],[4,10,18,9,6])
    def test_no_missing_as_zero(self):
        self.assertIsNone(load()[0]['formalized_persons']); self.assertEqual(load()[-1]['formalized_persons'],17)
    def test_distinct_units(self):
        self.assertEqual(analyze(load())['convicted_persons_period'],40)
        self.assertEqual(sum(r['conviction_cases'] for r in load()),35)
    def test_request_growth(self):
        self.assertEqual(analyze(load())['judicial_requests_change_24_25_pct'],33.33)

if __name__=='__main__': unittest.main()
