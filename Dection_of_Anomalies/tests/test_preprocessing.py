import unittest
from firewall_anomaly.preprocessing.pipeline import Preprocessor


class TestPreprocessor(unittest.TestCase):
    def test_features(self):
        logs = [
            {"timestamp": "2024-01-01 10:00:00", "src_ip": "10.0.0.1", "dst_ip": "10.0.0.2", "src_port": 12345, "dst_port": 80, "protocol": "tcp", "action": "allow"}
        ]
        pre = Preprocessor()
        df = pre.normalize(logs)
        X, y = pre.feature_matrix(df)
        self.assertEqual(X.shape[1] > 0, True)
        self.assertEqual(len(y), 1)


if __name__ == "__main__":
    unittest.main()