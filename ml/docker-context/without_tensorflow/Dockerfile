FROM python:3.10-slim

RUN pip install --no-cache-dir -U pip && \
    pip install --no-cache-dir \
      azureml-mlflow \
      azure-ai-ml \
      azure-identity \
      azure-keyvault-secrets \
      azure-storage-blob \
      "numpy>=1.24.4,<2.0" \
      "pandas>=2.0.0" \
      polars \
      pyarrow \
      Unidecode \
      openpyxl \
      statsmodels \
      scikit-learn==1.5.1 \
      xgboost==2.0.3 \
      "lightgbm>=4.6.0" \
      hyperopt \
      matplotlib \
      scipy==1.11.4 \
      mlflow==3.5.0 \
      "cloudpickle>=2.0.0"

