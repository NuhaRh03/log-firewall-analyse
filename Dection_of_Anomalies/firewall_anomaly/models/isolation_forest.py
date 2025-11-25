from typing import Optional
import numpy as np
from sklearn.ensemble import IsolationForest


class IsolationForestModel:
    def __init__(self, n_estimators: int = 100, contamination: Optional[float] = None):
        cont = contamination if contamination is not None else "auto"
        self.model = IsolationForest(n_estimators=n_estimators, contamination=cont, random_state=42)

    def fit(self, X: np.ndarray) -> None:
        self.model.fit(X)

    def score(self, X: np.ndarray) -> np.ndarray:
        return -self.model.decision_function(X)

    def predict(self, X: np.ndarray) -> np.ndarray:
        return (self.model.predict(X) == -1).astype(int)