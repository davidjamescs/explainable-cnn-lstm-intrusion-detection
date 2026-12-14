# Research Notebooks

This directory contains the computational notebooks for the research project:

**Explainable Machine Learning for Intrusion Detection in IoT and Enterprise Networks**

The notebooks implement the research workflow, from dataset inspection and preprocessing to CNN-LSTM model development, explainability analysis, cross-dataset evaluation, and behavioural fidelity assessment.

## Notebook Workflow

| Notebook | Description |
|---|---|
| `01_Dataset_Audit.ipynb` | Inspects datasets and examines their structure and data quality. |
| `02_Preprocessing.ipynb` | Prepares datasets for model training and evaluation. |
| `03_CNN_LSTM_Training.ipynb` | Implements and trains the CNN-LSTM intrusion detection model. |
| `04_Model_Evaluation.ipynb` | Evaluates model performance using classification metrics. |
| `05_LIME_Explanations.ipynb` | Generates local explanations using LIME. |
| `06_SHAP_Explanations.ipynb` | Generates feature-attribution explanations using SHAP. |
| `07_XAI_Stability.ipynb` | Examines the stability of explainability results. |
| `08_XAI_Comparison.ipynb` | Compares SHAP and LIME explanations. |
| `09_Cross_Dataset_Analysis.ipynb` | Consolidates and examines cross-dataset experimental results. |
| `10_Behavioural_Fidelity_&_TOP-K_Completeness.ipynb` | Investigates explanation fidelity and Top-K completeness. |

## Execution Order

The notebooks are numbered to reflect the intended research workflow. Where a notebook depends on datasets, processed files, trained models, or results generated earlier, those prerequisites should be available before execution.

## Environment and Configuration

The project uses Python and the libraries specified in the root-level `requirements.txt`.

Project directory configuration is centralised in `project_config.py` to support consistent access to the research datasets, processed data, trained models, and results.

The experiments were developed using Google Colab.

## Reproducibility

For reproducibility, use the specified dependencies, preserve the original dataset splits, and maintain the documented project directory structure.

Dataset files, trained model files, and generated experimental artifacts are maintained separately from this notebook directory.
