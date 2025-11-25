# API Overview

- `collectors.file_tailer.FileTailer`: streaming lines with rotation handling
- `parsers.*Parser`: vendor-specific parsing to normalized dicts
- `preprocessing.Preprocessor`: normalization and feature extraction
- `models.*Model`: anomaly detection models with `fit`, `score`, `predict`
- `rules.RuleEngine`: rule-based baseline producing anomaly flags
- `evaluation.compute_metrics`: precision, recall, ROC, detection and false positive rates
- `visualization.plots`: ROC and time series plots