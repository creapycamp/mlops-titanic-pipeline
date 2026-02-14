PYTHON=python

.PHONY: setup download-data preprocess features train predict evaluate all clean

setup:
	$(PYTHON) -m pip install -r requirements.txt

download-data:
	$(PYTHON) src/download_data.py

preprocess:
	$(PYTHON) src/preprocess.py

features:
	$(PYTHON) src/feature_engineering.py

train:
	$(PYTHON) src/train.py

predict:
	$(PYTHON) src/predict.py

evaluate:
	$(PYTHON) src/evaluate.py

all: setup download-data preprocess features train predict evaluate

clean:
	del /Q data\raw\* 2>nul
	del /Q data\processed\* 2>nul
	del /Q features\* 2>nul
	del /Q models\* 2>nul
	del /Q results\* 2>nul
