
from sqlalchemy import Column, Integer, String, Text, TIMESTAMP, text
from app.database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    external_id = Column(String(100), unique=True, nullable=False)
    title = Column(String(500), nullable=False)
    authors = Column(Text, nullable=True)
    publisher = Column(String(255), nullable=True)
    published_date = Column(String(50), nullable=True)
    isbn = Column(String(20), nullable=True)
    categories = Column(Text, nullable=True)
    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )
    updated_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP"),
        server_onupdate=text("CURRENT_TIMESTAMP")
    )


class IntegrationLog(Base):
    __tablename__ = "integration_logs"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    search_query = Column(String(255), nullable=True)
    total_fetched = Column(Integer, default=0)
    inserted = Column(Integer, default=0)
    updated = Column(Integer, default=0)
    rejected = Column(Integer, default=0)
    status = Column(String(50), nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(
        TIMESTAMP,
        server_default=text("CURRENT_TIMESTAMP")
    )

