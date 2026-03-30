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
RUN pip install numpy
RUN pip install pandas
RUN pip install scipy
RUN pip install ruptures
RUN pip install google-api-core
RUN pip install ruptures
RUN pip install colour-science
RUN pip install "scikit-learn==1.7.1"
RUN pip install azure-storage-blob
RUN pip install azure-identity
