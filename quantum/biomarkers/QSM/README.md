# 📊 Machine Learning Pipelines Repository

This repository contains multiple machine learning pipelines built
around a common structure for data preparation and model execution.

Each project follows a consistent and modular workflow, making it easy
to extend, compare, and reuse across different domains.

------------------------------------------------------------------------

## 📂 Repository Structure

.
├── data/                     # Raw and processed datasets
├── data_preprocess/          # Data preprocessing files
│   └── train_USA_df_boosting.csv
├── demo_poblational/         # Population-based demos
├── demo_conductivity/        # Conductivity-related demos
├── demo_usg/                 # USG (ultrasound) demos
├── demo_volume/              # Volume estimation demos
├── sequential_model/         # Sequential model implementations
├── vendor/                   # External dependencies or third-party code
├── venv/                     # Virtual environment (optional, usually ignored)
└── README.md                 # Project documentation

### 🔹 Project Modules

Each `demo_*` folder represents a **self-contained machine learning
pipeline**, including:

-   Data preparation
-   Model training and evaluation
-   Input and output datasets
-   Project-specific README

Current projects:

-   **poblational** 
-   **conductivity**
-   **usg**
-   **volume**

All projects share the same internal structure and execution logic.

------------------------------------------------------------------------

## 🧩 Pipeline Architecture

Each project is based on a standardized 2-step workflow:

1.  **Data Preparation**
2.  **Model Execution**

### 🔄 Typical Flow

    Raw Data → Data Preparation → Processed Data → Model → Predictions / Metrics

------------------------------------------------------------------------

## 📊 Data Flow

Each pipeline typically includes:

### Input

-   Raw datasets (CSV, NPZ, or similar formats)

### Intermediate

-   Processed datasets (cleaned, transformed, split)

### Output

-   Predictions (CSV)
-   Metrics (R², MAE, MSE, etc.)
-   Optional model artifacts

Some pipelines may include additional steps such as feature selection or
dimensionality reduction.

------------------------------------------------------------------------

## ▶️ How to Run a Project

Each project is **independent** and should be executed from its own
directory.

### 1. Navigate to the project

``` bash
cd demo_pht
```

### 2. Run notebooks in order

``` bash
jupyter notebook 1_data_prepare.ipynb
jupyter notebook 2_run_model.ipynb
```

> Always run notebooks sequentially to ensure intermediate files are
> generated correctly.

------------------------------------------------------------------------

## ⚙️ Installation

Create a virtual environment:

``` bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

``` bash
pip install -r requirements.txt
```

Or install common libraries manually:

``` bash
pip install pandas numpy scikit-learn matplotlib jupyter
```

Some projects may require additional libraries (e.g., `pennylane`).

------------------------------------------------------------------------

## 🧪 Reusability & Design Principles

-   Modular → Each project is independent\
-   Reusable → Same structure across all pipelines\
-   Scalable → Easy to add new domains\
-   Consistent → Standard naming and workflow

------------------------------------------------------------------------

## 🚀 Adding a New Project

To create a new pipeline:

1.  Copy an existing `demo_*` folder\
2.  Replace input data\
3.  Adjust feature engineering / model logic if needed\
4.  Update the project-specific README

------------------------------------------------------------------------

## 🧼 Notes

-   Ensure file paths are correct inside notebooks\
-   Do not modify intermediate formats unless consistent across
    notebooks\
-   Prefer running inside a virtual environment\
-   Keep naming conventions aligned across projects

------------------------------------------------------------------------

## 🔮 Future Improvements

-   Centralized configuration (YAML/JSON)\
-   Pipeline automation\
-   Experiment tracking\
-   Conversion to production-ready modules

------------------------------------------------------------------------

## 📬 Contact

For questions, improvements, or contributions, feel free to open an
issue.
