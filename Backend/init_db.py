"""
Initialize the database with tables
Run this script to create all database tables
"""
from database import engine, Base
from models import User, Document, Conversation, Message, DocumentChunk

def init_database():
    """Create all tables in the database"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Database tables created successfully!")
    print("\nTables created:")
    print("- users")
    print("- documents")
    print("- conversations")
    print("- messages")
    print("- document_chunks (new)")

if __name__ == "__main__":
    init_database()
