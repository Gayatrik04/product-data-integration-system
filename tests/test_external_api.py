from app.external_api import transform_book, validate_book


def test_transform_book():

    sample_book = {
        "id": "book123",
        "volumeInfo": {
            "title": "Python Programming",
            "authors": ["John Smith"],
            "publisher": "ABC Publications",
            "publishedDate": "2025",
            "industryIdentifiers": [
                {
                    "type": "ISBN_13",
                    "identifier": "1234567890123"
                }
            ],
            "categories": ["Programming"]
        }
    }

    result = transform_book(sample_book)

    assert result["external_id"] == "book123"
    assert result["title"] == "Python Programming"
    assert result["authors"] == "John Smith"
    assert result["isbn"] == "1234567890123"
    assert result["categories"] == "Programming"


def test_validate_book():

    valid_book = {
        "external_id": "book123",
        "title": "Python Programming"
    }

    assert validate_book(valid_book) is True


def test_validate_book_missing_title():

    invalid_book = {
        "external_id": "book123",
        "title": None
    }

    assert validate_book(invalid_book) is False