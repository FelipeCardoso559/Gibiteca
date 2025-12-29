from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Comic(Base):
    __tablename__ = "comics"

    id = Column(Integer, primary_key=True)
    titulo = Column(String)
    url = Column(String, unique=True)
    editora = Column(String)
    ano = Column(String)
    numero = Column(String)
    capa_url = Column(String)
