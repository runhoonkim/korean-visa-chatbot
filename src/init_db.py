
from src.database import Base, engine

# Import models so SQLAlchemy registers their table definitions.
from src.models import Document, DocumentChunk


def init_db():
    """Create all registered database tables if they don't exist."""

    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully.")


if __name__ == "__main__":
    init_db()
