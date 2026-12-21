from sqlalchemy import Column, Integer, String
from .conexao import Base


class Livro(Base):
    __tablename__ = "livros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(150), nullable=False)
    autor = Column(String(150), nullable=False)
    editora = Column(String(100))
    ano_publicacao = Column(Integer)
    quantidade = Column(Integer, nullable=False, default=1)
