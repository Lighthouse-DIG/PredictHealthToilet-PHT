# 📘 Modeling Pipeline

End-to-end machine learning pipeline for feature selection, data preparation, and model training using a quantum-inspired approach.

This project implements a complete data processing and model training pipeline.
The workflow is divided into three notebooks that must be executed in order.

------------------------------------------------------------------------

## 📂 1. Input Data

The model is built from an original dataset in CSV format.

### 🔹 Dataset Used

The input file is:

    hpe_completo.csv

### 🔹 Features

- Contains numerical variables (features)
- Includes the target variable:
    - **Gold_Volume** → variable to predict

### 📍 Location

Place the file in:

    /data/hpe_completo.csv

> ⚠️ Make sure the path in the notebook matches this location.

------------------------------------------------------------------------

## 🔄 2. Pipeline Flow

Run in this order:

1. 1_data_column_reduction.ipynb
2. 2_data_prepare.ipynb
3. 3_run_model.ipynb

------------------------------------------------------------------------

## ▶️ How to Run

Execute the notebooks sequentially to ensure correct data flow:

1. Open `1_data_column_reduction.ipynb` and run all cells  
2. Open `2_data_prepare.ipynb` and run all cells  
3. Open `3_run_model.ipynb` and run all cells  

> ⚠️ Running them out of order may break the pipeline due to missing intermediate files.

------------------------------------------------------------------------

## 1️⃣ Data Column Reduction

### 🎯 Objective

Reduce dimensionality and select relevant variables.

### 🔧 Process

- Load `hpe_completo.csv`
- Define target variable (`Gold_Volume`)
- Scale data (MinMaxScaler)
- Feature selection:
    - SelectKBest
    - Random Forest
    - PCA
- Final feature selection

### 📤 Output

    dataset_reducido_top8_rf.csv

------------------------------------------------------------------------

## 2️⃣ Data Preparation

### 🎯 Objective

Prepare data for training.

### 🔧 Process

- Load reduced dataset
- Split X / y
- Train/Test split
- Scaling
- PCA (optional)
- Base model

### 📤 Output

    data_prepared.npz

Content:
- X_train
- X_test
- y_train
- y_test

------------------------------------------------------------------------

## 3️⃣ Model Training

### 🎯 Objective

Train the final model.

### 🔧 Process

- Load `.npz`
- Sequential model (quantum-inspired)
- Training
- Predictions

### 📊 Metrics

- R²
- MAE
- MSE

------------------------------------------------------------------------

## 🧾 Summary

Type         File
------------ ------------------------------
Input        hpe_completo.csv
Intermediate dataset_reducido_top8_rf.csv
Intermediate data_prepared.npz
Output       metrics + predictions

------------------------------------------------------------------------

## ⚠️ Notes

- Run in order
- Check paths
- Libraries:
    - numpy
    - pandas
    - scikit-learn
    - pennylane