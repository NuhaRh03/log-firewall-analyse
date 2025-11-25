import numpy as np
from sklearn.svm import OneClassSVM


class OneClassSVMModel:
    def __init__(self, nu: float = 0.1, kernel: str = "rbf", gamma: str = "scale"):
        self.model = OneClassSVM(nu=nu, kernel=kernel, gamma=gamma)

    def fit(self, X: np.ndarray) -> None:
        self.model.fit(X)

    def score(self, X: np.ndarray) -> np.ndarray:
        return -self.model.decision_function(X)

    def predict(self, X: np.ndarray) -> np.ndarray:
        return (self.model.predict(X) == -1).astype(int)