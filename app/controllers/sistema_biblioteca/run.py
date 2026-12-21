
import os
from flask import Flask, render_template, request, redirect, url_for, session

from app.controllers.sistema_biblioteca.dao.AdministradorDAO import AdministradorDAO
from app.controllers.sistema_biblioteca.controllers.LivroController import livro_bp
from app.controllers.sistema_biblioteca.controllers.AdministradorController import administrador_bp

app = Flask(
    __name__,
    template_folder=os.path.join(os.path.dirname(__file__), "templates")
)

app.secret_key = "chave-temporaria-biblioteca"

app.register_blueprint(livro_bp)
app.register_blueprint(administrador_bp)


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

