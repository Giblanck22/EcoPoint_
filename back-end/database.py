import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, DeclarativeBase

load_dotenv()
URL_BANCO = os.getenv('DATABASE_URL', 'sqlite:///./ecopoint.db')
engine = create_engine(URL_BANCO, connect_args={'check_same_thread': False, 'timeout': 10})

@event.listens_for(engine, 'connect')
def configurar_sqlite(conexao, registro):
    cursor = conexao.cursor()
    cursor.execute('PRAGMA foreign_keys=ON')
    cursor.close()

SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
