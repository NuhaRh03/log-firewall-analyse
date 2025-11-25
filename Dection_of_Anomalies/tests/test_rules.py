import unittest
import pandas as pd
from firewall_anomaly.rules.engine import RuleEngine


class TestRules(unittest.TestCase):
    def test_rules(self):
        df = pd.DataFrame({
            "src_ip": ["1.1.1.1"] * 25,
            "dst_port": list(range(25)),
            "action": ["deny"] * 25,
        })
        re = RuleEngine(port_scan_threshold=20)
        preds = re.evaluate(df)
        self.assertTrue((preds == 1).any())


if __name__ == "__main__":
    unittest.main()