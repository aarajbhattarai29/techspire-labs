# Retail Sales ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that processes retail sales data, performs data cleaning and validation, and loads the transformed data into a PostgreSQL database.

## 📌 Project Overview

This project demonstrates a basic data engineering workflow using a retail sales dataset.

The pipeline:

1. Extracts raw sales data from a CSV file.
2. Transforms and cleans the data using Python and Pandas.
3. Validates the transformed data.
4. Loads the cleaned data into PostgreSQL.
5. Runs automated tests to verify the transformation logic.

The project was built as part of my data engineering learning journey to develop practical experience with ETL pipelines, Python, SQL, PostgreSQL, data validation, and testing.

## 🏗️ Pipeline Architecture

```text
Raw CSV Data
     │
     ▼
   Extract
     │
     ▼
   Transform
     │
     ├── Clean missing values
     ├── Standardise data
     └── Transform fields
     │
     ▼
   Validate
     │
     ▼
PostgreSQL Database
     │
     ▼
   Analysis
```

## 🛠️ Technologies Used

* Python
* Pandas
* PostgreSQL
* SQL
* psycopg2
* python-dotenv
* pytest
* Git & GitHub

## 📂 Project Structure

```text
retail-sales-etl-pipeline/
│
├── data/
│   ├── raw/
│   │   └── sales.csv
│   └── processed/
│       └── clean_sales.csv
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   ├── etl.py
│   └── pipeline.py
│
├── tests/
│   └── test_transform.py
│
├── load_to_postgres.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔄 ETL Process

### 1. Extract

The pipeline reads the raw retail sales data from a CSV file using Pandas.

### 2. Transform

The raw data is cleaned and transformed before being stored as processed data.

Examples include:

* Handling missing values
* Removing invalid records where required
* Standardising data types
* Preparing the dataset for database loading

### 3. Validate

Validation checks are performed to ensure that the transformed data meets the expected requirements before it is loaded into the database.

### 4. Load

The validated dataset is loaded into a PostgreSQL database using `psycopg2`.

The database contains a `sales` table with fields including:

* Transaction ID
* Customer ID
* Product
* Province
* Quantity
* Unit Price
* Transaction Date
* Payment Method
* Total Sales

## 🧪 Testing

Automated tests are written using `pytest` to verify the transformation logic.

Run the tests with:

```bash
python -m pytest
```

## 🔐 Environment Variables

Database credentials are not stored directly in the source code.

The project uses a `.env` file for sensitive configuration.

Example:

```text
POSTGRES_PASSWORD=your_password
```

The `.env` file is excluded from Git using `.gitignore`.

## ▶️ Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/Vulaniperseve/retail-sales-etl-pipeline.git
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure PostgreSQL

Create a PostgreSQL database named:

```text
retail_sales
```

Create a `.env` file containing your PostgreSQL password.

### 4. Run the pipeline

```bash
python src/pipeline.py
```

The pipeline will extract the raw data, transform it, validate it, and load the resulting records into PostgreSQL.

## 📊 Example Pipeline Result

The pipeline successfully processed the retail sales dataset and loaded the transformed records into PostgreSQL.

Example output:

```text
Extracted 13 records.
Transformed 11 records.
Loaded 11 records into PostgreSQL.
ETL pipeline completed successfully!
```

## 🎯 Skills Demonstrated

This project demonstrates practical experience with:

* ETL pipeline development
* Python programming
* Pandas data manipulation
* Data cleaning
* Data validation
* PostgreSQL
* SQL
* Database connectivity
* Automated testing
* Environment variables and credential management
* Git and GitHub

## 🚀 Future Improvements

Potential improvements for future versions include:

* Add a larger real-world dataset
* Schedule the pipeline to run automatically
* Add logging and monitoring
* Add more comprehensive data-quality checks
* Containerise the pipeline using Docker
* Introduce Apache Airflow for workflow orchestration
* Build a data warehouse layer
* Create a dashboard for analysing the processed sales data
