from sqlalchemy import create_engine, Column, String, DateTime
from sqlalchemy.orm import sessionmaker, declarative_base
from datetime import datetime

# Define the base for declarative models
Base = declarative_base()

class GeneratedQuestionHash(Base):
    __tablename__ = 'generated_question_hashes'
    question_hash = Column(String, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.now)

    def __repr__(self):
        return f"<GeneratedQuestionHash(question_hash='{self.question_hash}')>"

# Database setup
DATABASE_URL = "sqlite:///./uniqueness.db"  # Local SQLite database file
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def create_db_and_tables():
    """Creates the database tables if they don't already exist."""
    Base.metadata.create_all(engine)

def get_db():
    """Dependency to get a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def add_question_hash(db_session, q_hash: str) -> None:
    """Adds a question hash to the database."""
    db_question_hash = GeneratedQuestionHash(question_hash=q_hash)
    db_session.add(db_question_hash)
    db_session.commit()
    db_session.refresh(db_question_hash)

def hash_exists(db_session, q_hash: str) -> bool:
    """Checks if a question hash already exists in the database."""
    return db_session.query(GeneratedQuestionHash).filter(
        GeneratedQuestionHash.question_hash == q_hash
    ).first() is not None

if __name__ == "__main__":
    create_db_and_tables()
    print("Database and tables created successfully (uniqueness.db).")
    # Example usage:
    # db = SessionLocal()
    # add_question_hash(db, "test_hash_123")
    # print(f"Hash 'test_hash_123' exists: {hash_exists(db, 'test_hash_123')}")
    # print(f"Hash 'non_existent_hash' exists: {hash_exists(db, 'non_existent_hash')}")
    # db.close()
