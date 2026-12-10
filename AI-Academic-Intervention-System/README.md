# AI-Powered Academic Intervention & Personalized Learning System

## Project Overview

An academic analytics application built using Python, Machine Learning, SQL, and Flask to analyze student performance, identify learning gaps, generate academic recommendations, and track interventions.

## Key Features

- Student performance analysis
- Machine Learning-based grade prediction
- Post-assessment and early prediction models
- Topic-wise learning gap identification
- Academic recommendations
- Intervention status management
- Interactive analytics dashboard
- REST API development using Flask
- MariaDB database integration

## Technology Stack

- Python
- Pandas and NumPy
- Scikit-learn
- Random Forest Regressor
- Flask and REST APIs
- MariaDB and SQL
- HTML, CSS and JavaScript
- Chart.js
- Google Colab

## Machine Learning Models

Two Random Forest Regression models are implemented.

1. Post-Assessment Prediction Model:
   Uses G1 and G2 along with other available features to predict G3.

2. Early Prediction Model:
   Excludes G1 and G2 to explore prediction using other available student information.

### Model Evaluation

The models were evaluated using one 80/20 train-test split.

| Metric | Post-Assessment Model | Early Prediction Model |
|---|---:|---:|
| MAE | 1.16 | 3.15 |
| RMSE | 1.95 | 3.94 |
| R-squared | 0.81 | 0.24 |

The post-assessment model performed better on this test split. The early prediction model is experimental and requires further improvement and independent validation.

## Dataset

The project uses the UCI Student Performance dataset (student-mat.csv).

- Records: 395
- Original columns: 33
- Target variable: G3

Dataset source:
https://archive.ics.uci.edu/dataset/320/student+performance

## Important Data Notes

- The original UCI dataset does not contain topic-level assessment marks.
- Topic-level assessment records for five demonstration students (STU001 to STU005) are simulated.
- These records demonstrate learning-gap analysis and intervention tracking.
- The demonstration IDs are artificial and are not original UCI student identifiers.
- The prediction API uses a test-set row index and does not link predictions to the simulated demonstration students.
- Learning-gap thresholds are illustrative and have not been independently validated.
- Model evaluation is based on one train-test split.

## Project Structure

```text
AI-Academic-Intervention-System/
├── app/
│   ├── models/
│   ├── templates/
│   ├── static/
│   ├── __init__.py
│   ├── app.py
│   └── database.py
├── database/
│   └── schema.sql
├── notebooks/
│   └── AI_Academic_Intervention_System.ipynb
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd AI-Academic-Intervention-System
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure MariaDB

Install and start MariaDB.

Execute the SQL statements in:

```text
database/schema.sql
```

The demonstration student records and related assessment, learning-gap, and intervention records must also be populated. The project notebook contains the database setup and demonstration-data insertion workflow.

### 4. Configure environment variables

Set these environment variables before running the application:

```text
DB_HOST=127.0.0.1
DB_USER=project_user
DB_PASSWORD=your_database_password
DB_NAME=academic_intervention
DB_PORT=3306
```

Never commit actual database credentials to GitHub.

### 5. Run the Flask application

Navigate to the application directory:

```bash
cd app
```

Start the application:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

Ensure MariaDB is running and the required tables and records are available.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/students` | Retrieve student records |
| GET | `/api/learning-gaps` | Retrieve learning gaps |
| GET | `/api/interventions` | Retrieve interventions |
| GET | `/api/student-report/<student_id>` | Retrieve a student report |
| POST | `/api/update-intervention` | Update intervention status |
| GET | `/api/predict/<student_index>` | Predict using the original model |
| GET | `/api/predict-model/<model_type>/<student_index>` | Select a prediction model |

## Current Project Status

Core data analysis, model training, database integration, Flask APIs, intervention management, and dashboard functionality have been implemented and tested.

The standalone Flask application, model loading, database connectivity, dashboard rendering, and seven API endpoints have passed local tests.

Cloud deployment, independent model validation, and further model improvements remain future enhancements.

## Future Enhancements

- Student-level prediction using validated student records
- Improved early-warning prediction model
- Automated learning-resource recommendations
- User authentication and role-based access
- Cloud deployment
- Model monitoring and retraining

## Author

Kathiravan N.
