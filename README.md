# Aerospace Cost Intelligence

An end-to-end data science and AI application for **aerospace cost estimation, data normalization, and historical estimate retrieval**.

The project demonstrates how structured cost data and unstructured estimating documents can be combined to help analysts develop more consistent, explainable, and data-driven cost estimates.

> **Note:** All program names, component information, cost records, and estimating documents used in this project are synthetic and were created specifically for demonstration purposes. No proprietary or confidential aerospace data is used.

---

## 1. Project Overview

Cost estimation can be difficult when historical information is spread across multiple systems and contains:

- Missing values
- Inconsistent naming conventions
- Different measurement units
- Duplicate records
- Outliers
- Different data formats
- Unstructured engineering or estimating documents

This project builds an end-to-end pipeline that:

1. Generates realistic synthetic aerospace cost data.
2. Cleans and normalizes inconsistent records.
3. Stores standardized data in a SQL database.
4. Trains multiple machine-learning models for cost prediction.
5. Compares models using standard regression metrics.
6. Selects the best-performing model.
7. Allows users to generate new cost estimates.
8. Retrieves relevant historical estimating documents to provide additional context.
9. Exposes the functionality through a Streamlit dashboard and FastAPI API.

---

# 2. System Architecture

```text
                Historical Data
                       |
          +------------+------------+
          |                         |
          v                         v
 Structured Cost Data       Estimating Documents
          |                         |
          v                         v
    ETL Pipeline              Text Processing
          |                         |
          v                         v
 Clean & Normalize              Retrieval
          |                         |
          v                         |
     SQL Database                  |
          |                         |
          v                         |
  Feature Engineering              |
          |                         |
          v                         |
 Machine Learning Models           |
          |                         |
          +------------+------------+
                       |
                       v
                Analyst Tools
                       |
             +---------+---------+
             |                   |
             v                   v
         FastAPI             Streamlit
```

---

# 3. Key Features

## Data Engineering

The project includes an ETL pipeline for transforming messy source data into a standardized analytical dataset.

Examples of inconsistencies include:

```text
F15
F-15
F 15
```

or different measurement units:

```text
1200 KG
2645 LB
```

The ETL pipeline maps these values to common representations before modeling.

The pipeline handles:

- Missing values
- Duplicate records
- Data type inconsistencies
- Unit conversions
- Category normalization
- Invalid values
- Outlier handling
- Standardized naming conventions

---

## Machine Learning Cost Estimation

The cleaned historical data is used to predict component costs.

Three regression models are compared:

- Linear Regression
- Random Forest Regressor
- XGBoost Regressor

The models use cost drivers such as:

- Component type
- Material
- Weight
- Quantity
- Manufacturing labor hours
- Engineering labor hours
- Complexity
- Program/platform characteristics

The best-performing model is automatically selected and saved for future predictions.

---

# 4. Model Evaluation

Models are evaluated using:

### Mean Absolute Error (MAE)

Measures the average absolute difference between predicted and actual costs.

Lower values indicate better predictions.

### Root Mean Squared Error (RMSE)

Measures prediction error while penalizing large mistakes more heavily.

### R² Score

Measures how much of the variation in historical cost is explained by the model.

Higher values indicate stronger model fit.

Example model comparison:

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | $62,336 | $85,548 | 0.891 |
| Random Forest | $82,409 | $108,312 | 0.825 |
| XGBoost | $56,360 | $79,282 | 0.906 |

For the current synthetic dataset, **XGBoost produced the strongest test-set performance**.

> These metrics are generated from synthetic demonstration data and should not be interpreted as performance on real aerospace cost data.

---

# 5. Historical Document Retrieval

Cost analysts often need more than a numerical prediction.

Historical estimating reports, engineering notes, supplier information, and program documentation may contain valuable context that is not available in structured databases.

The project therefore includes a document retrieval system.

Example question:

```text
What factors historically increased the cost of avionics components?
```

The system searches the available estimating documents and retrieves relevant historical information.

Conceptually:

```text
User Question
      |
      v
Text Processing
      |
      v
Document Retrieval
      |
      v
Relevant Historical Documents
      |
      v
Context for Analyst
```

This provides a foundation for a full Retrieval-Augmented Generation (RAG) architecture using transformer embeddings, vector databases, and Large Language Models.

---

# 6. Streamlit Dashboard

The project includes an interactive Streamlit application.

The dashboard contains three main areas.

## Cost Estimator

Users enter component characteristics such as:

```text
Component Type
Material
Weight
Quantity
Labor Hours
Engineering Hours
Complexity
```

The trained machine-learning model then generates an estimated cost.

---

## Model Performance

Users can review the performance of the different machine-learning models.

Metrics include:

- MAE
- RMSE
- R²

This makes it easier to understand why a particular model was selected.

---

## AI Cost Analyst

Users can search historical estimating documents using natural-language questions.

For example:

```text
What were the major cost drivers for similar components?
```

The system retrieves relevant historical information to help analysts understand the context surrounding previous estimates.

---

# 7. FastAPI Backend

The project also includes a REST API built with FastAPI.

Example endpoints:

```text
POST /estimate
```

Generates a cost estimate using the trained machine-learning model.

```text
POST /ask
```

Searches historical estimating documents for information relevant to an analyst's question.

This architecture allows the analytical functionality to be integrated into other applications.

---

# 8. Technology Stack

### Programming

- Python

### Data Processing

- Pandas
- NumPy

### Database

- SQLite
- SQL

### Machine Learning

- Scikit-learn
- XGBoost

### NLP / Document Processing

- Text preprocessing
- Document retrieval
- Natural-language querying

### API

- FastAPI
- Uvicorn

### User Interface

- Streamlit

### Visualization

- Plotly

### Model Persistence

- Joblib

---

# 9. Project Structure

```text
aerospace-cost-intelligence/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── documents/
│
├── models/
│   └── trained_model.pkl
│
└── src/
    ├── generate_data.py
    ├── etl.py
    ├── train.py
    ├── predict.py
    ├── retrieval.py
    └── api.py
```

### `generate_data.py`

Creates synthetic aerospace cost records containing realistic inconsistencies for demonstrating the data-cleaning pipeline.

### `etl.py`

Cleans, transforms, validates, and normalizes the raw data.

### `train.py`

Trains and evaluates the machine-learning models and saves the best-performing model.

### `predict.py`

Loads the trained model and generates new cost predictions.

### `retrieval.py`

Processes analyst questions and retrieves relevant historical estimating documents.

### `api.py`

Provides REST API endpoints using FastAPI.

### `app.py`

Provides the interactive Streamlit user interface.

---

# 10. Installation

Clone the repository:

```bash
git clone https://github.com/JavvajiVarun/aerospace-cost-intelligence.git
```

Move into the project directory:

```bash
cd aerospace-cost-intelligence
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

---

# 11. Generate the Dataset

Run:

```bash
python src/generate_data.py
```

This creates the synthetic historical cost data and estimating documents used by the application.

---

# 12. Run the ETL Pipeline

```bash
python src/etl.py
```

The ETL pipeline cleans and normalizes the generated data and prepares it for machine learning.

---

# 13. Train the Models

```bash
python src/train.py
```

The training pipeline:

1. Loads the processed data.
2. Performs feature preprocessing.
3. Splits the data into training and testing sets.
4. Trains Linear Regression.
5. Trains Random Forest.
6. Trains XGBoost.
7. Calculates MAE, RMSE, and R².
8. Selects the best-performing model.
9. Saves the trained model.

---

# 14. Run the Dashboard

Start the Streamlit application:

```bash
streamlit run app.py
```

Streamlit will provide a local URL that can be opened in a browser.

---

# 15. Run the API

Start the FastAPI server:

```bash
uvicorn src.api:app --reload
```

FastAPI automatically provides interactive API documentation at:

```text
http://127.0.0.1:8000/docs
```

---

# 16. Example Workflow

A typical workflow looks like:

```text
Raw Historical Data
        ↓
Data Validation
        ↓
ETL
        ↓
Normalization
        ↓
SQL Database
        ↓
Feature Engineering
        ↓
Model Training
        ↓
Model Evaluation
        ↓
Best Model Selection
        ↓
Cost Prediction
        ↓
Historical Document Retrieval
        ↓
Analyst Dashboard / API
```

---

# 17. Why This Project Matters

A cost estimate is more useful when analysts can understand both:

**What is the predicted cost?**

and

**What historical information supports the estimate?**

This project demonstrates how data engineering, statistical modeling, machine learning, NLP, APIs, and interactive analytics can be combined into a single decision-support workflow.

---

# 18. Future Improvements

Potential extensions include:

- Transformer-based document embeddings
- FAISS or Chroma vector database
- Full Retrieval-Augmented Generation (RAG)
- Large Language Model integration
- Source citations in generated answers
- SHAP-based model explainability
- Prediction intervals
- More advanced anomaly detection
- PostgreSQL support
- Airflow-based pipeline orchestration
- Databricks/PySpark processing
- Docker deployment
- Cloud deployment
- Model monitoring and drift detection

---

# 19. Disclaimer

This project is an independent portfolio project created for educational and demonstration purposes.

All aerospace programs, cost records, engineering information, and estimating documents contained in the project are **synthetic and fictional**.

The project does not contain proprietary, confidential, export-controlled, or government-sensitive information and is not affiliated with or endorsed by Boeing or any other aerospace company.

---

## Author

**Varun Reddy Javvaji**

GitHub: https://github.com/JavvajiVarun

LinkedIn: https://www.linkedin.com/in/varunjlinkdin
