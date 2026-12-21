from sqlalchemy import Column, Integer, String
from models.Conexao import Base

class Administrador(Base):
    __tablename__ = "administrador"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(50))
    usuario = Column(String(50))
    senha = Column(String(255))