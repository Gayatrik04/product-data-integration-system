
from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Product Data Integration System is running"


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_all_books():
    response = client.get("/books/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_book_by_id():
    response = client.get("/books/1")

    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert "title" in response.json()


def test_get_book_not_found():
    response = client.get("/books/9999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"

def test_get_sync_logs():
    response = client.get("/sync/logs")

    assert response.status_code == 200
    assert isinstance(response.json(), list)



@patch("app.routes.books.sync_books")
def test_sync_books(mock_sync):
    mock_sync.return_value = {
        "status": "success",
        "total_fetched": 10,
        "inserted": 2,
        "updated": 8,
        "rejected": 0
    }

    response = client.post("/books/sync")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "success"
    assert data["total_fetched"] == 10
    assert data["inserted"] == 2
    assert data["updated"] == 8
    assert data["rejected"] == 0

    mock_sync.assert_called_once_with("python programming")


@patch("app.routes.books.sync_books")
def test_sync_books_custom_query(mock_sync):
    mock_sync.return_value = {
        "status": "success",
        "total_fetched": 5,
        "inserted": 5,
        "updated": 0,
        "rejected": 0
    }

    response = client.post(
        "/books/sync?search_query=data science"
    )

    assert response.status_code == 200
    mock_sync.assert_called_once_with("data science")

@patch("app.routes.books.sync_books")
def test_sync_books_error(mock_sync):
    mock_sync.side_effect = Exception("External API failed")

    response = client.post("/books/sync")

    assert response.status_code == 500
