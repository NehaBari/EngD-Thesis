from sqlalchemy import create_engine

from sqlalchemy.orm import declarative_base, sessionmaker

# ---------------------------------------------------------------------
# DATABASE LOCATION
# ---------------------------------------------------------------------

# SQLite stores all data in a single file.
# If this file does not exist, SQLite will automatically create it.
#
# "sqlite:///" tells SQLAlchemy that we are using SQLite.
# "./smart_waiter.db" means the database file will be created
# in the current backend folder.

DATABASE_URL = "sqlite:///./smart_waiter.db"



# ---------------------------------------------------------------------
# DATABASE ENGINE
# ---------------------------------------------------------------------

# The engine is the connection between our Python application
# and the database.
#
# Think of it as a driver that knows how to communicate with SQLite.
#
# connect_args={"check_same_thread": False}
#
# SQLite normally only allows one thread to use the database.
# FastAPI can process multiple requests simultaneously,
# so we disable this restriction.

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread":False}
)

# ---------------------------------------------------------------------
# SESSION FACTORY
# ---------------------------------------------------------------------

# A Session represents one conversation with the database.
#
# Every time a user sends an API request,
# we will create a new Session using SessionLocal().
#
# autocommit=False
# -> Changes are NOT automatically saved.
#    We explicitly decide when to save using db.commit().
#
# autoflush=False
# -> SQLAlchemy will not automatically send changes
#    to the database before every query.
#
# bind=engine
# -> This session uses the engine we created above.

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine

)

# ---------------------------------------------------------------------
# BASE CLASS
# ---------------------------------------------------------------------

# Every database table (Customer, Order, MenuItem, etc.)
# will inherit from this Base class.
#
# SQLAlchemy uses it to understand:
# - what tables exist
# - what columns they have
# - how they relate to one another

Base = declarative_base()

# ---------------------------------------------------------------------
# DATABASE DEPENDENCY
# ---------------------------------------------------------------------

# This function provides a database session to every API endpoint.
#
# Example:
#
# @app.get("/menu")
# def get_menu(db: Session = Depends(get_db)):
#
# FastAPI automatically calls get_db()
# and gives the endpoint its own database session.

def get_db():
    # create a new database session

    db = SessionLocal()

    try:
        # Give the session to the API endpoint
        yield db
    finally:
        # Whether the request succeeds or fails
        # always close the database connection

        db.close()

    