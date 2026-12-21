from sqlalchemy.orm import Session
from ..models.conexao import engine
from ..models.Livro import Livro


class LivroDAO:

    # Inserir livro
    def inserir(self, livro):
        with Session(engine) as session:
            session.add(livro)
            session.commit()
            session.refresh(livro)
            return livro

    # Listar todos os livros
    def listar(self):
        with Session(engine) as session:
            return session.query(Livro).all()

    # Procurar livro pelo ID
    def procurar(self, id):
        with Session(engine) as session:
            return session.get(Livro, id)

    # Alterar livro
    def alterar(self, id, dados):
        with Session(engine) as session:
            livro = session.get(Livro, id)

            if livro is None:
                return False

            for campo, valor in dados.items():
                if hasattr(livro, campo) and campo != "id":
                    setattr(livro, campo, valor)

            session.commit()
            return True

    # Apagar livro
    def apagar(self, id):
        with Session(engine) as session:
            livro = session.get(Livro, id)

            if livro is None:
                return False

            session.delete(livro)
            session.commit()
            return True
