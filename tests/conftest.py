
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base
from app.models import Book

from app.routes.books import get_db as books_get_db
from app.routes.logs import get_db as logs_get_db


@pytest.fixture(autouse=True)
def setup_test_database():

    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    TestingSessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=test_engine
    )

    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[books_get_db] = override_get_db
    app.dependency_overrides[logs_get_db] = override_get_db

    # Add one sample book for testing
    db = TestingSessionLocal()

    sample_book = Book(
        id=1,
        external_id="test-book-001",
        title="Python Testing Book",
        authors="Test Author"
    )

    db.add(sample_book)
    db.commit()
    db.close()

    yield

    app.dependency_overrides.clear()

    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()
