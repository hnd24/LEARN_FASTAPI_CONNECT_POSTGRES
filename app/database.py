from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base 
from .core.setting import settings

print("Database URL in database.py:", settings.database_url)
engine = create_engine(settings.database_url,  future=True, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def init_db():
    from app import models  # Import models to register them with Base
    Base.metadata.create_all(bind=engine)

def disconnect_db():
    engine.dispose()

