# Quantum Regression Pipeline for HPE Prediction

This repository contains a Jupyter notebook that implements a complete data processing and quantum machine learning workflow for predicting **HPE** USG, Conductivity, and Volume values from engineered input features.

The notebook covers the full pipeline from dataset loading and preprocessing to dimensionality reduction, quantum model construction, training, evaluation, parameter export, full-dataset inference, and comparison with classical model predictions.

## ⚙️ Requirements

* Python ≥ 3.14.0
* requirements.txt

---

## Repository Structure
.
├── README.md
├── requirements.txt
├── rotxyz_qmlregression_hpe.ipynb
├── optimal_params_usg.csv
├── optimal_params_conductivity.csv
├── optimal_params_volume.csv
└── idx_test.csv

# HOW TO EXECUTE
1. Extract datasets used in code:
- hpe_completo.csv: Extracted from job XXXXX of pipeline XXXX.yaml
- predictions_usg.csv: Extracted from job XXXXX of pipeline XXXX.yaml
- predictions_conductivity.csv: Extracted from job XXXXX of pipeline XXXX.yaml
- predictions_volume.csv: Extracted from job XXXXX of pipeline XXXX.yaml
 
2. Install dependencies using pip:
```
pip install -r requirements.txt
```

3. Execute notebook 'rotxyz_qmlregressor_hpe.ipynb' (click 'Run All')

# Execution options
The following execution options can be set in cell 2:

1. TARGET_COL
- Choose between "Gold_USG", "Gold_Conductivity", "Gold_Volume"

1. TRAIN_MODEL (default value = False)
- If True the model is trained from scratch, and the trained parameters are used to make predictions

2. SAVE_PARAMS (default value = False)
- If True the trained parameters are saved to "{TARGET_COL}_trained_params.csv"

3. SAVE_PREDICTIONS (default value = False)
- If True the model predictions are saved to "hpe_dataset_with_{TARGET_COL}_predictions.csv"

---


## Overview

The objective of this project is to build a **quantum-enhanced regression model** capable of predicting the `HPE` target variables using a reduced set of selected statistical features.

The workflow combines:

- classical data preprocessing
- feature standardization
- principal component analysis (PCA)
- feature rescaling for quantum encoding
- a variational quantum neural network (QNN) implemented with PennyLane
- model training and evaluation
- export of learned parameters and predictions

## Notebook Contents

The notebook is structured as a sequential pipeline with the following stages:

### 1. Data loading

The dataset is loaded from a CSV file while restricting the imported columns to a predefined subset of features.

Main variables:
- `dataset_name`
- `TARGET_COL`
- `cols_sel`

### 2. Initial sanity checks

Basic dataset inspection is performed to verify:
- successful loading
- column types
- null counts
- first rows of the dataset
- summary statistics

### 3. Feature standardization

Selected input features are standardized using z-score normalization:

\[
z = \frac{x - \mu}{\sigma}
\]

Scaling statistics are stored so the transformation can be reversed later if needed.

Excluded from scaling:
- `Gold_USG`
- `Gold_Conductivity`
- `Gold_Volume`

### 4. Correlation analysis

A correlation matrix is computed and visualized using a heatmap in order to inspect linear dependencies and possible multicollinearity among input features.

### 5. Principal Component Analysis (PCA)

PCA is applied to the standardized features to reduce dimensionality while preserving most of the data variance.

The notebook includes:
- PCA loadings
- explained variance ratio
- cumulative explained variance
- creation of a reduced dataset using the first 8 principal components

### 6. Quantum data preparation

The PCA-reduced features are converted to `float64` and rescaled to the interval `[-1, 1]`, which is appropriate for quantum encoding.

The target variable is shifted so that its minimum value becomes zero.

### 7. Quantum model definition

A variational quantum neural network is built with PennyLane using:

- **4 qubits**
- **8 encoded features**
- **4 re-uploading layers**
- trainable single-qubit rotations (`RX`, `RY`, `RZ`)
- ring entanglement with `CNOT` gates
- expectation values of `PauliZ` as readout
- a classical linear head followed by a sigmoid-based range mapping

### 8. Circuit visualization

A helper circuit is defined to visualize the encoding stage only.

### 9. Parameter initialization or loading

The notebook supports two options:
- random initialization of trainable parameters (TRAIN_MODEL = True)
- loading previously optimized parameters from CSV (TRAIN_MODEL = False)

This makes it possible both to train from scratch and to resume from saved results.

### 10. Model training

If TRAIN_MODEL is set to True, the notebook trains the model from scratch.

Training is performed with:

- mean squared error (MSE) loss
- PennyLane `AdamOptimizer`
- shuffled mini-batch iteration
- train/test split using `scikit-learn`

Training progress is monitored by periodically printing:
- training MSE
- validation MSE

### 11. Model evaluation

The trained model is evaluated on the test set using:

- MAE
- accuracy within absolute error thresholds:
  - `acc1`
  - `acc2`
  - `acc4`
- coefficient of determination (`R²`)

Predictions are rounded to the nearest integer before metric computation.

### 12. Export of results

If the corresponding saving options are set to True, the notebook saves:

- trained model parameters to CSV (SAVE_PARAMS = True)
- full-dataset predictions to CSV (SAVE_PREDICTIONS = True)