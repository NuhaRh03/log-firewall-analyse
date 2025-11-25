import unittest
import numpy as np
from firewall_anomaly.evaluation.metrics import compute_metrics


class TestEval(unittest.TestCase):
    def test_metrics(self):
        y_true = np.array([0, 1, 0, 1])
        scores = np.array([0.1, 0.9, 0.2, 0.8])
        preds = np.array([0, 1, 0, 1])
        m = compute_metrics(y_true, scores, preds)
        self.assertIn("precision", m)
        self.assertIn("roc_auc", m)


if __name__ == "__main__":
    unittest.main()