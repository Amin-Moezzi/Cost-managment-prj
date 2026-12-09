
# Import the function to create the core database connection engine
from sqlalchemy import create_engine
# Import tools to create session factories and base model classes
from sqlalchemy.orm import DeclarativeBase, sessionmaker
# Import the application settings (which load from the .env file)
from config import settings

# Retrieve the database connection string from settings
DATABASE_URL = settings.DATABASE_URL

if not DATABASE_URL:
    raise RuntimeError("DataBase_url is not configured in .env file")

# Create the SQLAlchemy engine, which manages connections to the database
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
      
)

# Create a factory class that will generate new database sessions
SessionLocal = sessionmaker(
    # Disable automatic commits so we can manage transactions manually
    autocommit=False,
    # Disable automatic flushing to the database before queries
    autoflush=False,
    # Bind these sessions to the engine we created above
    bind=engine,
)

# Create a base class that all our database models (tables) will inherit from
class Base(DeclarativeBase):
    pass

# A FastAPI dependency function to manage database sessions per request
def get_db():
    # Create a new database session
    db = SessionLocal()
    try:
        # Yield the session to the route handler for use
        yield db
    finally:
        # Always close the session to release the connection back to the pool
        db.close()