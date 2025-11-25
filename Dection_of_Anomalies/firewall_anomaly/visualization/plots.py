from typing import Optional


def plot_roc(fpr, tpr, title: Optional[str] = None):
    import matplotlib.pyplot as plt
    plt.figure()
    plt.plot(fpr, tpr, label="ROC")
    plt.plot([0, 1], [0, 1], "--", color="gray")
    if title:
        plt.title(title)
    plt.xlabel("False Positive Rate")
    plt.ylabel("True Positive Rate")
    plt.legend()
    plt.tight_layout()
    return plt


def plot_anomalies_over_time(ts, scores, threshold: float):
    import matplotlib.pyplot as plt
    import numpy as np
    plt.figure()
    plt.plot(ts, scores, label="score")
    plt.plot(ts, np.full_like(scores, threshold), "--", label="threshold")
    plt.xlabel("time")
    plt.ylabel("anomaly score")
    plt.legend()
    plt.tight_layout()
    return plt