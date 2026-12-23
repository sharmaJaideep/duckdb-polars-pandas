# Default Home Credit input; override DATA_FILE to profile another CSV.
DATA_DIR ?= /Users/jaideepsharma/Documents/Projects/1_RISK_DATA_ENGINE/data/raw
DATA_FILE ?= $(DATA_DIR)/application_train.csv

# Install target
install:
	cd $(FOLDER) && poetry install --without dev

# Test target
test:
	cd $(FOLDER) && poetry run pytest

# Run target
run:
	cd $(FOLDER) && DATA_FILE="$(DATA_FILE)" poetry run python profile_dataset.py

benchmark:
	$(MAKE) run FOLDER=duckdb DATA_FILE="$(DATA_FILE)"
	$(MAKE) run FOLDER=polars DATA_FILE="$(DATA_FILE)"
	$(MAKE) run FOLDER=pandas DATA_FILE="$(DATA_FILE)"
