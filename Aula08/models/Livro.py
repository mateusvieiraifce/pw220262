from sqlalchemy import  Column, Integer, String
from models.Conexao import Base

class Produtos(Base):
    __tablename__ = "produtos"
    id = Column(Integer, primary_key=True, autoincrement=True)
    codigo = Column(String(50))
    descricao = Column(String(50))
    preco = Column(String(50))

from sqlalchemy import Column, Integer, String
from models.Conexao import Base

class Livro(Base):
    __tablename__ = "livros"

    id = Column(Integer, primary_key=True, autoincrement=True)
    codigo = Column(String(50))
    titulo = Column(String(100))
    autor = Column(String(100))
    editora = Column(String(100))
    isbn = Column(String(20))