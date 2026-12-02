from flask import  render_template, request
from models import Fornecedor
from main import app, Session
from werkzeug.security import generate_password_hash
from flask_login import login_required

@app.route("/fornecedor/cadastro", methods=["GET", "POST"])
def cadastro_fornecedor():
    return render_template("/fornecedor/cad.html")


@app.route("/fornecedor/salvar", methods=[ "POST"])
def salvar_fornecedor():
    
    if request.form.get('id'):
        session = Session() 
        user = session.get(Fornecedor.Fornecedor, request.form.get('id'))
        if user:
            user.razao_social = request.form['razao_social']
            user.fantasia = request.form['fantasia']
            user.cnpj = request.form['cnpj']
            user.IE = request.form['ie']
            user.cep = request.form['cep']
            user.endereco = request.form['endereco']
            user.bairro = request.form['bairro']
            user.cidade = request.form['cidade']
            user.estado = request.form['estado']
            user.tel = request.form['telefone']
            user.email = request.form['email']


            session.commit()
            return lista_fornecedor("Fornecedor editado com sucesso!!")
    else:
        obj = Fornecedor.Fornecedor(id=None,fantasia=request.form['fantasia'], 
                        razao_social=request.form['razao_social'],
                        cnpj=request.form['cnpj'],  
                        IE=request.form['ie'],
                        cep=request.form['cep'],
                        endereco=request.form['endereco'],
                        bairro=request.form['bairro'],
                        cidade=request.form['cidade'],
                        estado=request.form['estado'],
                        tel=request.form['telefone'],
                        email= request.form['telefone'],
                )
        session = Session() 
        session.add(obj)
        session.commit()

    return lista_fornecedor("Fornecedor cadastrado com sucesso!!")

 
@app.route("/fornecedor/deletar/<id>", methods=[ "GET"])
@login_required  
def deletar_fornecedor(id):
    session = Session() 
    user = session.get(Fornecedor.Fornecedor, id)
    if user:
        session.delete(user)
        session.commit()
    else:
        return lista_fornecedor("usuário nao existe!")
    return lista_fornecedor("Usuário apagado com sucesso!!")

@app.route("/fornecedor/editar/<id>", methods=[ "GET"])
@login_required  
def pre_editar_fornecedor(id):
    session = Session() 
    user = session.get(Fornecedor.Fornecedor, id)
    if user:
        return render_template("/fornecedor/cad.html", usuario=user)
    else:
        return lista_fornecedor("fornecedor nao existe!")

     
@app.route("/fornecedor", methods=["GET", "POST"])
@login_required
def lista_fornecedor(msg=None):
    session = Session() 
    all = session.query(Fornecedor.Fornecedor).all()
    return render_template("/fornecedor/list.html", objs=all, msg = msg)