
import os
import jwt
from datetime import datetime, timedelta, timezone

from flask import (
    Flask, render_template, request, redirect,
    url_for, session, jsonify
)

from app.controllers.sistema_biblioteca.dao.AdministradorDAO import AdministradorDAO
from app.controllers.sistema_biblioteca.controllers.LivroController import livro_bp
from app.controllers.sistema_biblioteca.controllers.AdministradorController import administrador_bp

app = Flask(
    __name__,
    template_folder=os.path.join(os.path.dirname(__file__), "templates")
)

app.secret_key = os.getenv("FLASK_SECRET_KEY", "chave-temporaria-biblioteca")
JWT_SECRET = os.getenv("JWT_SECRET", app.secret_key)
app.config["JWT_SECRET"] = JWT_SECRET

app.register_blueprint(livro_bp)
app.register_blueprint(administrador_bp)


# Login pela página HTML
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usuario = request.form.get("usuario")
        senha = request.form.get("senha")

        dao = AdministradorDAO()
        administrador = dao.autenticar(usuario, senha)

        if administrador:
            session["administrador_id"] = administrador.id
            session["administrador_nome"] = administrador.nome
            return redirect(url_for("inicio"))

        return render_template("login.html", erro="Usuário ou senha incorretos!")

    return render_template("login.html")


# Login pela API: gera e retorna o token JWT
@app.route("/api/login", methods=["POST"])
def login_api():
    dados = request.get_json(silent=True) or {}

    usuario = dados.get("usuario")
    senha = dados.get("senha")

    if not usuario or not senha:
        return jsonify({"erro": "Informe usuário e senha"}), 400

    dao = AdministradorDAO()
    administrador = dao.autenticar(usuario, senha)

    if not administrador:
        return jsonify({"erro": "Usuário ou senha incorretos"}), 401

    token = jwt.encode(
        {
            "administrador_id": administrador.id,
            "exp": datetime.now(timezone.utc) + timedelta(hours=1)
        },
        JWT_SECRET,
        algorithm="HS256"
    )

    return jsonify({
        "mensagem": "Login realizado com sucesso",
        "token": token
    }), 200


@app.route("/inicio")
def inicio():
    if "administrador_id" not in session:
        return redirect(url_for("login"))

    return render_template(
        "inicio.html",
        nome=session["administrador_nome"]
    )


@app.route("/sair")
def sair():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)

