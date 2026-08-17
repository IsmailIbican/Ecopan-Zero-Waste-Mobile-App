from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Creating database connection : 
SQLALCHEMY_DATABASE_URL = "postgresql://ecopantry_user:supersecretpassword@localhost:5432/ecopantry_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)

# Session Controller :
SessionLocal = sessionmaker(autocommit = False, autoflush= False, bind= engine)

Base = declarative_base()

def get_db() :
    db = SessionLocal()
    try : 
        yield db
    finally : 
        db.close()

