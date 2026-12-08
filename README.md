# Cellula MLOps — Project 2

Deployment, containerization, and testing of a House Price Prediction model.

This repository has two parts:

## Part 1 — Docker Assignments

Each folder contains a `assignment_XX_history.sh` file with the commands I ran and short explanations, plus any extra files (Dockerfile, app, compose file) used in that task.

| # | Topic |
|---|---|
| 01 | Install Docker and verify it |
| 02 | Download and inspect the Nginx image |
| 03 | Run the first container (image vs container) |
| 04 | Publish a container port |
| 05 | Container lifecycle commands (create, start, exec, stop, rm) |
| 06 | Environment variables |
| 07 | Docker volumes and data persistence |
| 08 | Bind mounts |
| 09 | Build an image with a Dockerfile |
| 10 | Image tags |
| 11 | Dockerize a small Python app |
| 12 | `.dockerignore` |
| 13 | User-defined networks |
| 14 | Docker Compose (Flask app) |
| 15 | Resource limits (memory and CPU) |

---

## Part 2 — House Price Prediction Project

A reproducible ML project (Scikit-learn, DVC, MLflow) extended with a REST API, a Docker image, and automated tests.

### What was added in this project

- **FastAPI** service that loads the saved preprocessor, scaler, and Linear Regression model and returns a predicted price.
- **Pydantic** input validation (invalid or missing fields return HTTP 422).
- **Dockerfile** to package and run the API in a container.
- **Pytest** tests for the API, preprocessing, and the model.

### Model results

Linear Regression was the best model on the test set:

| Model | MAE | RMSE | R² |
|---|---|---|---|
| Linear Regression | 97,631 | 156,193 | 0.775 |
| Random Forest | 141,581 | 200,124 | 0.631 |
| Decision Tree | 167,883 | 236,121 | 0.486 |

### Run it locally

```bash
cd Reproducible_ml_project
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

uvicorn api.main:app --reload
```

Open the Swagger UI at http://127.0.0.1:8000/docs

### Run it with Docker

```bash
cd Reproducible_ml_project
docker build -t house-price-api:1.0 .
docker run -d --name house-price-container -p 8000:8000 house-price-api:1.0
```

Then open http://localhost:8000/docs

### API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check that the API is running |
| POST | `/predict` | Predict a house price |

Example request body for `POST /predict`:

```json
{
  "bedrooms": 3,
  "bathrooms": 2,
  "sqft_living": 1800,
  "sqft_lot": 5000,
  "floors": 1,
  "waterfront": 0,
  "view": 0,
  "condition": 3,
  "sqft_above": 1500,
  "sqft_basement": 300,
  "yr_built": 1990,
  "yr_renovated": 0,
  "city": "Seattle",
  "statezip": "WA 98103",
  "sale_month": 6,
  "is_renovated": 0
}
```

Example response:

```json
{ "predicted_price": 123456.78 }
```

### Run the tests

```bash
cd Reproducible_ml_project
python -m pytest -v
```

| File | What it tests |
|---|---|
| `tests/test_api.py` | Home endpoint, valid prediction, invalid / missing / extra fields |
| `tests/test_preprocessing.py` | Preprocessor output shape and unknown categories |
| `tests/test_model.py` | Model and scaler loading, prediction output |

### Re-run the ML pipeline (optional)

```bash
dvc repro
```

---

## Repository structure

```text
project_2_cellula_mlops/
├── Docker_Assignments/
│   ├── Assignment_01/ ... Assignment_15/
│   └── .gitignore
└── Reproducible_ml_project/
    ├── api/            # FastAPI app and Pydantic schemas
    ├── config/         # params.yaml
    ├── data/           # raw and processed data (DVC)
    ├── models/         # trained models, preprocessor, scaler
    ├── reports/        # metrics and plots
    ├── src/            # pipeline scripts
    ├── tests/          # Pytest tests
    ├── Dockerfile
    ├── dvc.yaml
    ├── requirements.txt
    └── README.md       # detailed project documentation
```

For full details about the ML pipeline, DVC, and MLflow, see `Reproducible_ml_project/README.md`.

## Tech stack

Python · Scikit-learn · Pandas · DVC · MLflow · FastAPI · Pydantic · Uvicorn · Docker · Docker Compose · Pytest
