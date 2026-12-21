
from flask import Blueprint, render_template, request, redirect, url_for, jsonify

from ..dao.LivroDAO import LivroDAO
from ..models.Livro import Livro
from ..Autenticacao import token_obrigatorio

livro_bp = Blueprint("livros", __name__, url_prefix="/livros")

dao = LivroDAO()


# Listar livros - protegido por JWT
@livro_bp.route("/", methods=["GET"])
@token_obrigatorio
def listar():
    livros = dao.listar()
    return jsonify([
        {
            "id": livro.id,
            "titulo": livro.titulo,
            "autor": livro.autor,
            "editora": livro.editora,
            "ano_publicacao": livro.ano_publicacao,
            "quantidade": livro.quantidade
        }
        for livro in livros
    ])


# Cadastrar livro - protegido por JWT
@livro_bp.route("/cadastrar", methods=["POST"])
@token_obrigatorio
def cadastrar():
    dados = request.get_json(silent=True) or {}

    livro = Livro(
        titulo=dados.get("titulo"),
        autor=dados.get("autor"),
        editora=dados.get("editora"),
        ano_publicacao=dados.get("ano_publicacao"),
        quantidade=int(dados.get("quantidade") or 1)
    )

    if not livro.titulo or not livro.autor:
        return jsonify({"erro": "Título e autor são obrigatórios"}), 400

    dao.inserir(livro)

    return jsonify({"mensagem": "Livro cadastrado com sucesso!"}), 201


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


