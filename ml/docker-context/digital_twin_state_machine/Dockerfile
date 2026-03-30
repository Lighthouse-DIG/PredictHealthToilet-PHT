#FROM ubuntu:22.04
FROM python:3.10-slim

# - Install python version (if needed)
#   RUN apt-get update && apt-get install -y software-properties-common \
#       && add-apt-repository ppa:deadsnakes/ppa \
#       && apt-get update \
#       && apt-get install -y python3.10 python3.10-dev python3.10-venv python3-pip build-essential

#   RUN ln -f /usr/bin/python3 /usr/bin/python
#   RUN ln -f /usr/bin/pip3 /usr/bin/pip
#   RUN pip install -U pip

# Install python dependencies
RUN pip install pandas
RUN pip install "python-statemachine>=2.5.0"
RUN pip install requests
RUN pip install pydantic
RUN pip install deep-translator
RUN pip install azure-identity
RUN pip install azure-keyvault-secrets
RUN pip install azure-ai-ml