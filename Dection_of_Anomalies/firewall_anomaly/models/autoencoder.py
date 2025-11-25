import numpy as np
from sklearn.neural_network import MLPRegressor


class AutoencoderModel:
    def __init__(self, hidden_ratio: float = 0.5, max_iter: int = 200):
        self.hidden_ratio = hidden_ratio
        self.max_iter = max_iter
        self.model = None

    def fit(self, X: np.ndarray) -> None:
        n = X.shape[1]
        h = max(1, int(n * self.hidden_ratio))
        self.model = MLPRegressor(hidden_layer_sizes=(h,), activation="relu", solver="adam", max_iter=self.max_iter, random_state=42)
        self.model.fit(X, X)

    def score(self, X: np.ndarray) -> np.ndarray:
        recon = self.model.predict(X)
        err = ((X - recon) ** 2).sum(axis=1)
        return err

    def predict(self, X: np.ndarray, threshold: float = None) -> np.ndarray:
        s = self.score(X)
        if threshold is None:
            threshold = np.percentile(s, 95)
        return (s >= threshold).astype(int)