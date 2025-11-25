# Model Architectures

```mermaid
flowchart LR
A[Raw Logs] --> B[Parser]\nB --> C[Preprocessor]\nC --> D[Features]\nD --> E1[Isolation Forest]\nD --> E2[One-Class SVM]\nD --> E3[Autoencoder]\nE1 --> F[Scores]\nE2 --> F\nE3 --> F\nF --> G[Evaluation & Visualization]
```