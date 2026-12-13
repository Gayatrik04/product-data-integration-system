
from app.database import SessionLocal
from app.models import Book, IntegrationLog
from app.external_api import fetch_books, transform_book, validate_book


def sync_books(search_query="python programming"):
    db = SessionLocal()

    inserted = 0
    updated = 0
    rejected = 0
    total_fetched = 0

    try:
        raw_books = fetch_books(search_query)
        total_fetched = len(raw_books)

        for raw_book in raw_books:
            book_data = transform_book(raw_book)

            if not validate_book(book_data):
                rejected += 1
                continue

            existing_book = db.query(Book).filter(
                Book.external_id == book_data["external_id"]
            ).first()

            if existing_book:
                for key, value in book_data.items():
                    setattr(existing_book, key, value)

                updated += 1

            else:
                new_book = Book(**book_data)
                db.add(new_book)
                inserted += 1

        log = IntegrationLog(
            search_query=search_query,
            total_fetched=total_fetched,
            inserted=inserted,
            updated=updated,
            rejected=rejected,
            status="success"
        )

        db.add(log)
        db.commit()

        return {
            "total_fetched": total_fetched,
            "inserted": inserted,
            "updated": updated,
            "rejected": rejected,
            "status": "success"
        }

    except Exception as error:
        db.rollback()

        try:
            log = IntegrationLog(
                search_query=search_query,
                total_fetched=total_fetched,
                inserted=0,
                updated=0,
                rejected=rejected,
                status="failed",
                error_message=str(error)
            )

            db.add(log)
            db.commit()

        except Exception:
            db.rollback()

        raise

    finally:
        db.close()