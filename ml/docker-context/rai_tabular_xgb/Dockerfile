#  RAI of Azure ML
FROM mcr.microsoft.com/azureml/responsibleai-tabular:latest

#  pip
RUN pip install --upgrade pip

# SDK v2 (avoid azureml.core)
RUN pip install --no-cache-dir \
    azure-ai-ml
#  XGBoost 
RUN pip install --no-cache-dir \
    xgboost==2.0.3 \
    numpy>=1.24.4,<2.0 \
    scikit-learn==1.5.1 \
    scipy==1.11.4 \
    pandas>=2.0.0 \
    cloudpickle>=2.0.0

# Verification
RUN python -c "import xgboost; print(f'XGBoost version: {xgboost.__version__}')"
RUN python -c "import numpy; print(f'NumPy version: {numpy.__version__}')"
RUN python -c "from azure.ai import ml; import azure.ai.ml; print(f'azure-ai-ml version: {azure.ai.ml.__version__}')"  
