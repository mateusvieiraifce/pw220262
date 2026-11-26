from flask import  render_template, request
from models import Contas, Fornecedor
from main import app, Session
from flask_login import login_required


@app.route("/contas/cadastro", methods=["GET", "POST"])
@login_required
def cadastro_contas():
    session = Session()
    fornecedores = session.query(Fornecedor.Fornecedor).all()
    return render_template("/contas/cad.html", fornecedores=fornecedores)

@app.route("/contas/salvar", methods=[ "POST"])
@login_required
def salvar_contas():
    if request.form.get('id'):
        session = Session() 
        conta = session.get(Contas.Contas, request.form.get('id'))
        if conta:
            conta.descricao = request.form['descricao']
            conta.id_fornecedor = request.form['id_fornecedor']
            conta.valor = request.form['valor']
            conta.vencimento = request.form['vencimento']
            session.commit()
            return lista_contas("Conta editada com sucesso!!")
    else:
        obj = Contas.Contas(id=None, descricao=request.form['descricao'], id_fornecedor=request.form['id_fornecedor'], valor=request.form['valor'], vencimento=request.form['vencimento'])
        session = Session() 
        session.add(obj)
        session.commit()

    return lista_contas("Conta cadastrada com sucesso!!")

@app.route("/contas", methods=["GET", "POST"])
@login_required
def lista_contas(msg=None):
    session = Session() 
    all = session.query(Contas.Contas).order_by(Contas.Contas.vencimento.asc()).all()
    return render_template("contas/list.html", contas=all, msg = msg)

@app.route("/contas/deletar/<id>", methods=[ "GET"])
@login_required
def deletar_contas(id):
    session = Session() 
    conta = session.get(Contas.Contas, id)
    if conta:
        session.delete(conta)
        session.commit()
    else:
        return lista_contas("Conta não existe!")
    return lista_contas("Conta apagada com sucesso!!")

@app.route("/contas/editar/<id>", methods=[ "GET"])
@login_required
def pre_editar_contas(id):
    session = Session() 
    conta = session.get(Contas.Contas, id)
    fornecedores = session.query(Fornecedor.Fornecedor).all()
    print(fornecedores)
    if conta:
        return render_template("/contas/cad.html", obg=conta, allF=fornecedores)
    else:
        return lista_contas("Conta não existe!")