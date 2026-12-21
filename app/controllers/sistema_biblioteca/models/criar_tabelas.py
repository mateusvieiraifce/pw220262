from .conexao import Base, engine
from .Livro import Livro
from .Administrador import Administrador

Base.metadata.create_all(bind=engine)

print("Tabelas criadas com sucesso!")
