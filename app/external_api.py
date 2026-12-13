
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://www.googleapis.com/books/v1/volumes"

API_KEY = os.getenv("GOOGLE_BOOKS_API_KEY")


def fetch_books(search_query="python programming"):

    if not API_KEY:
        raise ValueError("Google Books API key not found")

    params = {
        "q": search_query,
        "maxResults": 10,
        "key": API_KEY
    }

    response = requests.get(
        API_URL,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    return data.get("items", [])


def transform_book(book):

    info = book.get("volumeInfo", {})

    # Extract ISBN
    identifiers = info.get("industryIdentifiers", [])

    isbn = None

    for identifier in identifiers:
        if identifier.get("type") == "ISBN_13":
            isbn = identifier.get("identifier")
            break

    if isbn is None:
        for identifier in identifiers:
            if identifier.get("type") == "ISBN_10":
                isbn = identifier.get("identifier")
                break

    # Create standardized book record
    transformed_book = {
        "external_id": book.get("id"),
        "title": info.get("title"),
        "authors": ", ".join(info.get("authors", [])),
        "publisher": info.get("publisher"),
        "published_date": info.get("publishedDate"),
        "isbn": isbn,
        "categories": ", ".join(info.get("categories", []))
    }

    return transformed_book


def validate_book(book):

    if not book.get("external_id"):
        return False

    if not book.get("title"):
        return False

    return True



if __name__ == "__main__":

    books = fetch_books()

    transformed_books = []
    rejected_count = 0

    for book in books:

        transformed = transform_book(book)

        if validate_book(transformed):
            transformed_books.append(transformed)
        else:
            rejected_count += 1

    print("Total fetched:", len(books))
    print("Valid books:", len(transformed_books))
    print("Rejected books:", rejected_count)

    for book in transformed_books:
        print(book)


