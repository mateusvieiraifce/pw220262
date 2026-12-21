
from ..models.Administrador import Administrador
from ..models.conexao import Session


class AdministradorDAO:

    def inserir(self, administrador):
        session = Session()
        try:
            session.add(administrador)
            session.commit()
            session.refresh(administrador)
            session.expunge(administrador)
            return administrador
        except Exception as erro:
            session.rollback()
            print("Erro ao inserir administrador:", erro)
            return None
        finally:
            session.close()

    def listar(self):
        session = Session()
        try:
            return session.query(Administrador).all()
        finally:
            session.close()

    def procurar_por_id(self, id):
        session = Session()
        try:
            return session.query(Administrador).filter_by(id=id).first()
        finally:
            session.close()

    def alterar(self, id, dados):
        session = Session()
        try:
            administrador = session.query(Administrador).filter_by(id=id).first()

            if administrador:
                administrador.nome = dados["nome"]
                administrador.usuario = dados["usuario"]
                administrador.senha = dados["senha"]
                session.commit()
                return administrador

            return None
        except Exception as erro:
            session.rollback()
            print("Erro ao alterar administrador:", erro)
            return None
        finally:
            session.close()

    def apagar(self, id):
        session = Session()
        try:
            administrador = session.query(Administrador).filter_by(id=id).first()

            if administrador:
                session.delete(administrador)
                session.commit()
                return True

            return False
        except Exception as erro:
            session.rollback()
            print("Erro ao apagar administrador:", erro)
            return False
        finally:
            session.close()

    def autenticar(self, usuario, senha):
        session = Session()
        try:
            administrador = session.query(Administrador).filter_by(
                usuario=usuario,
                senha=senha
            ).first()

            if administrador:
                session.expunge(administrador)

            return administrador
        finally:
            session.close()

