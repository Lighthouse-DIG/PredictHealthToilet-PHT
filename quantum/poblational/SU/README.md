# ⚛️ Hybrid Quantum Regression with PCA & Data Re-Uploading

This project implements a **hybrid quantum-classical regression pipeline** combining:

* Classical preprocessing (scaling + PCA)
* A **Quantum Neural Network (QNN)** using PennyLane
* A classical output head for final prediction

The workflow is designed for **tabular data with strong imbalance**, and includes:

* training
* inference
* evaluation
* comparison with classical baselines

---

## 📁 Project Structure

```
.
├── README.md
├── requirements.txt
├── rotxyz_qmlregressor.ipynb
├── optimal_params_poblational_model.csv   # optional (pretrained)
```

---

## ⚙️ Requirements

* Python ≥ 3.14.0
* requirements.txt

---

# HOW TO EXECUTE
1. Extract datasets used in code:
- usa_train_data.csv: Extracted from job XXXXX of pipeline XXXX.yaml
- cat_test_data.csv: Extracted from job XXXXX of pipeline XXXX.yaml
- predictions_poblational_usa.csv: Extracted from job XXXXX of pipeline XXXX.yaml
- predictions_poblational_cat.csv: Extracted from job XXXXX of pipeline XXXX.yaml
 
2. Install dependencies using pip:
```
pip install -r requirements.txt
```

3. Execute notebook 'rotxyz_qmlregressor.ipynb' (click 'Run All')

# Execution options
The following execution options can be set in cell 2:

1. TRAIN_MODEL (default value = False)
- If True the model is trained from scratch, and the trained parameters are used to make predictions

2. SAVE_PARAMS (default value = False)
- If True the trained parameters are saved to 'trained_params_poblational_model.csv'

3. SAVE_PREDICTIONS (default value = False)
If True:
- saves model predictions to 'usa_train_data_with_predictions.csv' (USA)
- saves model predictions to 'cat_test_data_with_predictions.csv' (CAT)

---

## 🔄 Pipeline Overview

### 1. Data Preparation

* Load dataset:
  `usa_train_data.csv`

* Target:

```
weekly_county_tot_hri_agg
```

* Handle imbalance:

  * keep all non-zero rows
  * keep only **8% of zero-target rows**

---

### 2. Feature Engineering

#### Split

* `X`: input features
* `y`: target

#### Standardization

* Applied to numeric columns only
* Excludes:

  * `county_fips` (ID)
  * `week` (time)
  * `season_gaussian`

#### PCA

* Reduce dimensionality
* Keep **7 principal components**

#### Final Features

```
7 PCA components + 1 seasonal feature = 8 features
```

---

### 3. Feature Scaling (Model Input)

| Feature type | Range   |
| ------------ | ------- |
| PCA          | [-1, 1] |
| season       | [0, 1]  |

---

## ⚛️ Quantum Model

### Architecture

* 4 qubits
* 4 layers
* Data re-uploading

### Encoding

* Features 1–4 → `RY`
* Features 5–8 → `RZ`

### Variational Block

* RX, RY, RZ rotations
* Ring entanglement (CNOT)

### Output

* Pauli-Z expectations → classical linear layer → sigmoid

```
prediction ∈ [0, TARGET_MAX]
```

---

## 🏋️ Training

* Loss: **MSE**
* Optimizer: `qml.AdamOptimizer`
* Learning rate: `0.02`
* Mini-batch training (batch size = 32)

---

## 📊 Evaluation

Metrics (after rounding predictions):

* MAE
* Accuracy:

  * Acc@1
  * Acc@2
  * Acc@4
* R² score (optional)

Visualizations:

* True vs predicted scatter
* Error histogram

---

## 🔮 Inference

### Full Training Dataset

Output:

```
usa_train_data_with_predictions.csv
```

---

### CAT Test Dataset

Input:

```
cat_test_data.csv
```

Output:

```
cat_test_data_with_predictions.csv
```

---

## 📈 Model Comparison

External benchmarks:

### CAT Dataset

* `predictions_poblational_cat.csv`

### USA Dataset

* `predictions_poblational_usa.csv`

Comparison includes:

* Classical vs Quantum predictions
* MSE, MAE, accuracy
* Error distributions

---

## 💾 Saving & Loading Parameters

### Save trained model

```
optimal_params_poblational_model.csv
```

### Load model

* Reconstruct:

  * quantum weights
  * head weights
  * bias

* Convert to PennyLane tensors:

```python
weights = onp.array(weights, requires_grad=True)
```

---

## ⚠️ Important Notes

* **Do not refit scaler or PCA on test data**
* Feature order must remain consistent
* Scaling must match training exactly
* Quantum models are sensitive to initialization

---

## 🧠 Key Ideas

* PCA reduces dimensionality → fewer qubits needed
* Data re-uploading → increases model expressivity
* Hybrid model → combines quantum + classical strengths
* Sigmoid output → stable bounded regression

---

## ✅ Recommended Workflow

1. Run preprocessing
2. **Load pretrained parameters**
3. Run inference
4. Evaluate results
5. Compare with classical models

---

## 🧪 Summary

This project demonstrates a complete **hybrid quantum-classical ML pipeline**:

* Classical preprocessing handles complexity
* Quantum circuit learns nonlinear representations
* Model supports both:

  * training from scratch
  * inference from saved parameters

---
---