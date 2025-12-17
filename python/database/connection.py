from sqlalchemy import *
from sqlalchemy.orm import *

from .config import *


DATABASE_URL = (
    f"postgresql+psycopg://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL, echo=False)


SessionLocal = sessionmaker(bind=engine)

def get_session():
    return SessionLocal()