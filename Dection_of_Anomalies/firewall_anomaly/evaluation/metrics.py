from typing import Dict
import numpy as np
from sklearn.metrics import precision_score, recall_score, roc_auc_score


def compute_metrics(y_true: np.ndarray, scores: np.ndarray, preds: np.ndarray) -> Dict[str, float]:
    y_true = y_true.astype(int)
    preds = preds.astype(int)
    precision = precision_score(y_true, preds, zero_division=0)
    recall = recall_score(y_true, preds, zero_division=0)
    try:
        roc = roc_auc_score(y_true, scores)
    except Exception:
        roc = 0.0
    tp = int(((preds == 1) & (y_true == 1)).sum())
    fn = int(((preds == 0) & (y_true == 1)).sum())
    fp = int(((preds == 1) & (y_true == 0)).sum())
    tn = int(((preds == 0) & (y_true == 0)).sum())
    detection_rate = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    false_positive_rate = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    return {
        "precision": precision,
        "recall": recall,
        "roc_auc": roc,
        "detection_rate": detection_rate,
        "false_positive_rate": false_positive_rate,
    }