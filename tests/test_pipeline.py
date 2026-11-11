import unittest,tempfile,csv,json
from pathlib import Path
from consentfault.experiment import Config,run
class PipelineTest(unittest.TestCase):
    def test_artifacts_and_denominators(self):
        with tempfile.TemporaryDirectory() as d:
            c=Config(horizon=15,revoke_at=5,seeds=2,outages=(0,),cache_intervals=(10,),severities=(0,),conflicts=(0,),depths=(1,),bootstrap=10)
            m=run(c,d)
            self.assertEqual(m['run_rows'],10); self.assertEqual(m['decision_rows'],150)
            self.assertTrue((Path(d)/'tradeoff.png').stat().st_size>0)
            with (Path(d)/'runs.csv').open() as f:
                rows=list(csv.DictReader(f))
            for r in rows:
                self.assertEqual(int(r['legitimate_denominator'])+int(r['unauthorized_denominator']),15)
                self.assertLessEqual(float(r['unauthorized_rate']),1)
            with (Path(d)/'decisions.csv').open() as f:
                self.assertEqual(len(list(csv.DictReader(f))),150)
