from sqlalchemy import Column, Integer, String
from .conexao import Base


class Administrador(Base):
    __tablename__ = "administradores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(150), nullable=False)
    usuario = Column(String(100), unique=True, nullable=False)
    senha = Column(String(255), nullable=False)
