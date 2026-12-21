
from flask import Blueprint, render_template, request, redirect, url_for

from ..dao.AdministradorDAO import AdministradorDAO
from ..models.Administrador import Administrador

administrador_bp = Blueprint(
    "administradores",
    __name__,
    url_prefix="/administradores"
)

dao = AdministradorDAO()


# Listar administradores
@administrador_bp.route("/")
def listar():
    administradores = dao.listar()
    return render_template(
        "administradores.html",
        administradores=administradores
    )


# Cadastrar administrador
@administrador_bp.route("/cadastrar", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        administrador = Administrador(
            nome=request.form.get("nome"),
            usuario=request.form.get("usuario"),
            senha=request.form.get("senha")
        )

        resultado = dao.inserir(administrador)

        if resultado:
            return redirect(url_for("administradores.listar"))

        return render_template(
            "cadastrar_administrador.html",
            erro="Não foi possível cadastrar. Verifique se o usuário já existe."
        )

    return render_template("cadastrar_administrador.html")


# Editar administrador
@administrador_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    administrador = dao.procurar_por_id(id)

    if administrador is None:
        return redirect(url_for("administradores.listar"))

    if request.method == "POST":
        dados = {
            "nome": request.form.get("nome"),
            "usuario": request.form.get("usuario"),
            "senha": request.form.get("senha")
        }

        resultado = dao.alterar(id, dados)

        if resultado:
            return redirect(url_for("administradores.listar"))

        return render_template(
            "editar_administrador.html",
            administrador=administrador,
            erro="Não foi possível atualizar os dados."
        )

    return render_template(
        "editar_administrador.html",
        administrador=administrador
    )


# Excluir administrador
@administrador_bp.route("/excluir/<int:id>")
def excluir(id):
    dao.apagar(id)
    return redirect(url_for("administradores.listar"))
