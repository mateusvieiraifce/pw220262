
from flask import Blueprint, render_template, request, redirect, url_for

from ..dao.LivroDAO import LivroDAO
from ..models.Livro import Livro

livro_bp = Blueprint("livros", __name__, url_prefix="/livros")

dao = LivroDAO()


# Listar livros
@livro_bp.route("/")
def listar():
    livros = dao.listar()
    return render_template("livros.html", livros=livros)


# Cadastrar livro
@livro_bp.route("/cadastrar", methods=["GET", "POST"])
def cadastrar():
    if request.method == "POST":
        livro = Livro(
            titulo=request.form.get("titulo"),
            autor=request.form.get("autor"),
            editora=request.form.get("editora"),
            ano_publicacao=request.form.get("ano_publicacao") or None,
            quantidade=int(request.form.get("quantidade") or 1)
        )

        dao.inserir(livro)
        return redirect(url_for("livros.listar"))

    return render_template("cadastrar_livro.html")


# Editar livro
@livro_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    livro = dao.procurar(id)

    if livro is None:
        return redirect(url_for("livros.listar"))

    if request.method == "POST":
        dados = {
            "titulo": request.form.get("titulo"),
            "autor": request.form.get("autor"),
            "editora": request.form.get("editora"),
            "ano_publicacao": request.form.get("ano_publicacao") or None,
            "quantidade": int(request.form.get("quantidade") or 1)
        }

        dao.alterar(id, dados)
        return redirect(url_for("livros.listar"))

    return render_template("editar_livro.html", livro=livro)


# Excluir livro
@livro_bp.route("/excluir/<int:id>")
def excluir(id):
    dao.apagar(id)
    return redirect(url_for("livros.listar"))

