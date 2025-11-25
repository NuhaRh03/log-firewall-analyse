import unittest
import numpy as np
from firewall_anomaly.models.isolation_forest import IsolationForestModel
from firewall_anomaly.models.one_class_svm import OneClassSVMModel
from firewall_anomaly.models.autoencoder import AutoencoderModel


class TestModels(unittest.TestCase):
    def setUp(self):
        rng = np.random.RandomState(42)
        normal = rng.normal(0, 1, size=(200, 5))
        anomaly = rng.normal(5, 1, size=(10, 5))
        self.X = np.vstack([normal, anomaly])

    def test_iforest(self):
        m = IsolationForestModel()
        m.fit(self.X)
        s = m.score(self.X)
        self.assertEqual(len(s), len(self.X))

    def test_ocsvm(self):
        m = OneClassSVMModel()
        m.fit(self.X)
        s = m.score(self.X)
        self.assertEqual(len(s), len(self.X))

    def test_autoencoder(self):
        m = AutoencoderModel()
        m.fit(self.X)
        s = m.score(self.X)
        self.assertEqual(len(s), len(self.X))


if __name__ == "__main__":
    unittest.main()