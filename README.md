# Product Data Integration & Management System

A Python-based backend application that integrates book data from the Google Books API, transforms and validates records, and stores them in a MySQL database. The application uses FastAPI to provide REST endpoints for book management, data synchronization, and integration log monitoring.

## Technologies Used

- Python
- FastAPI
- MySQL
- SQLAlchemy
- Google Books API
- Pydantic
- Pytest
- Uvicorn
- Git and GitHub

## Features

- **External API Integration:** Fetches book information from the Google Books API.
- **Data Transformation:** Converts external API responses into a standardized data structure.
- **Data Validation:** Validates book records before database insertion.
- **Database Operations:** Inserts new records and updates existing books using their external IDs.
- **Duplicate Prevention:** Uses unique external book IDs to avoid duplicate records.
- **Integration Logging:** Maintains logs of successful and failed synchronization operations.
- **REST API Development:** Provides endpoints to retrieve books, synchronize data, and view integration logs.
- **Error Handling:** Handles API, database, and synchronization errors.
- **Automated Testing:** Tests API endpoints, data transformation, validation, and error handling using Pytest.

## Project Structure

```text
product-data-integration-system/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── external_api.py
│   ├── sync_service.py
│   │
│   └── routes/
│       ├── books.py
│       └── logs.py
│
├── tests/
│   ├── conftest.py
│   ├── test_api.py
│   └── test_external_api.py
│
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check application status |
| GET | `/health` | Check API health |
| GET | `/books/` | Retrieve all books |
| GET | `/books/{book_id}` | Retrieve a book by ID |
| POST | `/books/sync` | Fetch and synchronize books |
| GET | `/sync/logs` | Retrieve synchronization logs |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Gayatrik04/product-data-integration-system.git
cd product-data-integration-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory:

```env
GOOGLE_BOOKS_API_KEY=your_google_books_api_key

DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=product_integration_db
```

### 6. Create the Database

Create a MySQL database named:

```sql
CREATE DATABASE product_integration_db;
```

Create the required `books` and `integration_logs` tables using the SQL definitions provided in the project setup.

### 7. Run the Application

```bash
uvicorn app.main:app --reload
```

The application will run at:

`http://127.0.0.1:8000`

### 8. Access API Documentation

FastAPI provides interactive API documentation at:

`http://127.0.0.1:8000/docs`

## Running Tests

Execute the following command to run the automated test suite:

```bash
python -m pytest -v
```

The tests cover API responses, book retrieval, synchronization behavior, data transformation, validation, and error handling.

## Application Workflow

1. Send a synchronization request through the FastAPI endpoint.
2. Fetch book records from the Google Books API.
3. Transform the external response into a standardized format.
4. Validate the transformed records.
5. Insert new books or update existing records in MySQL.
6. Store synchronization results in the integration logs.
7. Retrieve books and logs through REST API endpoints.

## Learning Outcomes

- Integrating third-party REST APIs with Python.
- Developing backend applications using FastAPI.
- Performing database operations using SQLAlchemy and MySQL.
- Implementing data transformation and validation.
- Handling exceptions and maintaining integration logs.
- Writing automated tests using Pytest.

---

**Note:** Keep API keys and database credentials in environment variables. Never commit the `.env` file to GitHub.