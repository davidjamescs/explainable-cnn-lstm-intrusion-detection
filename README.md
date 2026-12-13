# Explainable CNN-LSTM for Intrusion Detection in IoT and Enterprise Networks

An MSc research project investigating the performance, interpretability and stability of Explainable Artificial Intelligence (XAI) techniques applied to CNN-LSTM-based network intrusion detection.

## Research Overview

This project explores how deep learning can support the detection of malicious network traffic and how explainability methods can make model predictions more transparent.

The research combines a Convolutional Neural Network–Long Short-Term Memory (CNN-LSTM) architecture with two post-hoc explainability techniques:

- **SHAP** — Shapley Additive Explanations
- **LIME** — Local Interpretable Model-Agnostic Explanations

The study examines predictive performance, explanation stability, agreement between explanation methods and cross-dataset behaviour.

## Research Objectives

1. Develop and evaluate a CNN-LSTM model for network intrusion detection.
2. Apply SHAP and LIME to explain model predictions.
3. Investigate the stability of generated explanations.
4. Compare SHAP and LIME explanations.
5. Examine model performance and explainability across different network intrusion datasets.

## Datasets

The research uses the following datasets:

- UNSW-NB15
- CICIDS2017
- TON_IoT
- Edge-IIoTset

Dataset files are not included in this repository. Users must obtain them from their respective authorised sources.

## Methodology

The experimental workflow covers:

1. Dataset auditing
2. Data preprocessing
3. CNN-LSTM model training
4. Model evaluation
5. LIME explanations
6. SHAP explanations
7. Explainability stability analysis
8. SHAP-LIME comparison
9. Cross-dataset analysis
10. Behavioural fidelity and Top-K completeness analysis

## Repository Structure

```text
explainable-cnn-lstm-intrusion-detection/
│
├── notebooks/
│   ├── 01_Dataset_Audit.ipynb
│   ├── 02_Preprocessing.ipynb
│   ├── 03_CNN_LSTM_Training.ipynb
│   ├── 04_Model_Evaluation.ipynb
│   ├── 05_LIME_Explanations.ipynb
│   ├── 06_SHAP_Explanations.ipynb
│   ├── 07_XAI_Stability.ipynb
│   ├── 08_XAI_Comparison.ipynb
│   ├── 09_Cross_Dataset_Analysis.ipynb
│   └── 10_Behavioural_Fidelity_&_TOP-K_Completeness.ipynb
│
├── project_config.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies

- Python
- TensorFlow / Keras
- NumPy
- Pandas
- Scikit-learn
- SHAP
- LIME
- Matplotlib
- Jupyter Notebook / Google Colab

## Reproducibility

The project uses a shared configuration file (`project_config.py`) to manage dataset, processed-data, model and results directories.

The default project directory is configured for Google Colab:

```text
/content/drive/MyDrive/Explainable_CNN_LSTM_IDS
```

The project root can also be overridden using the `IDS_PROJECT_ROOT` environment variable.

Install the listed dependencies with:

```bash
pip install -r requirements.txt
```

Dataset files, trained model files and generated experimental results are maintained separately and are not automatically included in this repository.

## Research Status

This repository contains the computational notebooks and supporting configuration for the research. Experimental reproducibility and final repository validation are ongoing.

## Author

**David James**

MSc Computer Science  
Federal University Lokoja, Nigeria

Research Interests: Explainable Artificial Intelligence, Machine Learning, Cybersecurity, Network Intrusion Detection and Deep Learning.

GitHub: https://github.com/davidjamescs
