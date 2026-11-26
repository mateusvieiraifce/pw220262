from sqlalchemy import  Column, Integer, String, Float, DateTime
from models.Conexao import Base

from sqlalchemy.orm import  relationship
from sqlalchemy import ForeignKey

class Contas(Base):
    __tablename__ = "contas"
    id = Column(Integer, primary_key=True, autoincrement=True)
    id_fornecedor = Column(Integer, ForeignKey('fornecedor.id'))
    descricao = Column(String(50))
    valor = Column(Float(10, 2))
    vencimento = Column(DateTime)
    fornecedor = relationship('Fornecedor', 
                              primaryjoin='Contas.id_fornecedor == Fornecedor.id')

    def __init__(self, id, id_fornecedor, descricao, valor, vencimento):
        self.id = id
        self.id_fornecedor = id_fornecedor
        self.descricao = descricao
        self.valor = valor
        self.vencimento = vencimento
        
    def to_dict(self):
        return {
            "id": self.id,
            "id_fornecedor": self.id_fornecedor,
            "descricao": self.descricao,
            "valor": self.valor,
            "vencimento": self.vencimento
        }   
    