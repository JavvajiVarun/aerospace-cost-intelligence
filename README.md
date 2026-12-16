# Aerospace Cost Intelligence — Interview Demo

A portfolio project aligned to data/cost modeling work: messy-data ETL, SQL persistence, statistical/ML cost estimation, and retrieval-grounded analysis of unstructured estimating notes.

## Run
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python src/generate_data.py
python src/etl.py
python src/train.py
streamlit run app.py
```

## Optional API
From the project root:
```bash
uvicorn src.api:app --reload
```
Open `/docs` in the local FastAPI server for interactive endpoints.

## Architecture
1. Synthetic historical cost records include deliberately inconsistent platform/supplier values and missing numeric data.
2. ETL standardizes business values, imputes missing fields, writes a clean CSV, and loads SQLite.
3. Training compares Linear Regression, Random Forest, and XGBoost using MAE/RMSE/R2 and persists the best pipeline.
4. The dashboard provides cost estimation, model comparison, and retrieval over unstructured historical notes.
5. FastAPI exposes `/estimate` and `/ask`.

## Interview note
All data is synthetic and all documents are fictional. State this clearly in a demonstration. The lightweight retrieval module is intentionally offline/reproducible; a production extension would replace lexical retrieval with transformer embeddings + a vector index and optionally an LLM grounded on retrieved chunks.
