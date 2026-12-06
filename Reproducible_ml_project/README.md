# House Price Prediction — MLOps Project

Cellula MLOps Internship — Project 2.

A reproducible Machine Learning project for predicting house prices using Scikit-learn, MLflow, and DVC. The project also provides a REST API using FastAPI, Docker containerization, and automated testing with Pytest.

## Project Features

- Data preprocessing and cleaning.
- Feature engineering and scaling.
- Training and evaluation of multiple Machine Learning models.
- Experiment tracking using MLflow.
- Data and pipeline versioning using DVC.
- REST API for house price prediction using FastAPI.
- Docker containerization and deployment.
- Automated testing using Pytest.

## Project Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

The raw dataset is tracked by DVC (`data/raw/data.csv.dvc`). If `data/raw/data.csv` is missing, download it from Kaggle and place it in `data/raw/`, then run:

```bash
dvc checkout
```

## Run the Machine Learning Pipeline

Run the complete pipeline:

```bash
dvc repro
```

Alternatively:

```bash
python main.py
```

The pipeline includes:

1. Data preprocessing.
2. Feature engineering.
3. Feature scaling.
4. Model training:
   - Linear Regression
   - Decision Tree
   - Random Forest
5. Model evaluation.

Optional data exploration:

```bash
python src/data_exploration.py
```

Quick prediction demo:

```bash
python src/predict.py
```

## MLflow Experiment Tracking

Start the MLflow UI:

```bash
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

Open:

`http://127.0.0.1:5000`

MLflow tracks experiment parameters, evaluation metrics (MAE, MSE, RMSE, and R2), and model artifacts.

## FastAPI REST API

The project provides a REST API that uses the trained Linear Regression model to predict house prices.

The API loads the saved preprocessing object, scaler, and trained model from the `models/` directory.

### Run the API Locally

Make sure the trained model files exist, then run:

```bash
uvicorn api.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/predict` | Predict a house price |

### Swagger UI

Open the interactive API documentation:

`http://127.0.0.1:8000/docs`

Use the `POST /predict` endpoint to submit house features and receive a predicted price.

### Input Validation

The API uses Pydantic schemas to validate incoming data.

Examples of validation rules:

- Bedrooms must be greater than zero.
- Bathrooms and living area must be positive.
- Waterfront must be 0 or 1.
- View must be between 0 and 4.
- Condition must be between 1 and 5.
- Sale month must be between 1 and 12.

Invalid inputs return an HTTP 422 response.

## Docker Deployment

The API is containerized using Docker.

### Build the Docker Image

From the project root directory:

```bash
sudo docker build -t house-price-api:1.0 .
```

### Run the Container

```bash
sudo docker run -d --name house-price-container -p 8000:8000 house-price-api:1.0
```

### Verify the Container

```bash
sudo docker ps
```

### View Container Logs

```bash
sudo docker logs house-price-container
```

### Access the API

Open:

`http://localhost:8000/docs`

The API can now be tested through Swagger UI while running inside the Docker container.

### Stop and Remove the Container

```bash
sudo docker stop house-price-container
sudo docker rm house-price-container
```

### Docker Files

- `Dockerfile`: Defines the application image and startup command.
- `.dockerignore`: Excludes unnecessary files such as virtual environments, Git metadata, datasets, and temporary files from the Docker build context.

## Automated Testing

The project uses Pytest to test preprocessing, model prediction, and API functionality.

Run all tests:

```bash
python -m pytest -v
```

Test files:

| File | Purpose |
|---|---|
| `tests/test_api.py` | Tests API endpoints and valid/invalid requests |
| `tests/test_preprocessing.py` | Tests preprocessing and unknown categories |
| `tests/test_model.py` | Tests model, scaler, and prediction functionality |

The test suite covers:

- API home endpoint.
- Successful house price prediction.
- Invalid input values.
- Missing required fields.
- Unexpected extra fields.
- Preprocessing output.
- Handling unknown categories.
- Model prediction output.

## Data Versioning and Reproducibility

The project uses DVC to track datasets and pipeline outputs.

To reproduce the pipeline:

```bash
dvc repro
```

To compare parameter changes:

```bash
dvc params diff data-v1 data-v2
```

To compare evaluation metrics:

```bash
dvc metrics diff data-v1 data-v2
```

To retrieve an earlier version:

```bash
git checkout data-v1
dvc checkout
```

Reproducibility is supported through:

- Fixed random seeds.
- Centralized configuration in `config/params.yaml`.
- Pinned dependencies in `requirements.txt`.
- DVC-tracked data and pipeline outputs.

## Project Structure

```text
Reproducible_ml_project/
│
├── api/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── config/
│   └── params.yaml
│
├── data/
│   ├── raw/
│   └── processed/
│
├── models/
│   ├── linear_regression.pkl
│   ├── decision_tree.pkl
│   ├── random_forest.pkl
│   ├── preprocessor.pkl
│   └── scaler.pkl
│
├── reports/
│
├── src/
│
├── tests/
│   ├── test_api.py
│   ├── test_model.py
│   └── test_preprocessing.py
│
├── Dockerfile
├── .dockerignore
├── requirements.txt
├── dvc.yaml
├── dvc.lock
├── README.md
└── main.py
```

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- MLflow
- DVC
- FastAPI
- Pydantic
- Uvicorn
- Docker
- Pytest
