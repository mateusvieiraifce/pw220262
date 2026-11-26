from flask import  render_template, request
from models import Usuario
from main import app, Session
from werkzeug.security import generate_password_hash
from flask_login import login_required

@app.route("/v1/users", methods=["GET"])
def users_all():

    """
    Lista todos os usuários
    ---
    tags:
      - Usuários
    responses:
      200:
        description: Lista de usuários
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              nome:
                type: string
              usuario:
                type: string
              senha:
                type: string
    """
    try:
        all = Session().query(Usuario.Usuario).all();
        return [user.to_dict() for user in all], 200
    except Exception as e:
        print(e)
        return {"error": "Erro interno"}, 500
    

@app.route("/v1/users/<int:user_id>", methods=["GET"])
def users_by_id(user_id):
    try:
        user = Session().query(Usuario.Usuario).filter(Usuario.Usuario.id == user_id).first()
        if user:
            return user.to_dict(), 200
        else:
            return {"error": "User not found"}, 404
    except Exception as e:
        print(e)
        return {"error": "Erro interno"}, 500   
        


def validate_user_data(data):
    required_fields = ["usuario", "nome", "senha"]
    missing_fields = [field for field in required_fields if field not in data]
    return missing_fields;

@app.route("/v1/users", methods=["POST"])
def users_create():   
    try:
        data = request.get_json()
        
        if data is None:
            return {"error": "Invalid JSON"}, 400

        missing_fields = validate_user_data(data)
        
        if len(missing_fields) > 0:
            return {"error": "Missing required fields: " + ", ".join(missing_fields)}, 400
        
        hashed_password = generate_password_hash(data["senha"])
        user = Usuario.Usuario(
            id=None, 
            usuario=data["usuario"],
            nome=data["nome"],
            senha=hashed_password
        )
        session = Session()
        session.add(user)
        session.commit()
        return user.to_dict(), 201
    except Exception as e:
        print(e)
        return {"error": "Erro interno"}, 500


@app.route("/v1/users/<int:user_id>", methods=["DELETE"])
def delete_by_id(user_id):
    try:
        session = Session()
        user = session.query(Usuario.Usuario).filter(Usuario.Usuario.id == user_id).first()
        if not user:
            return {"error": "User not found"}, 404
        session.delete(user)
        session.commit()
        return {"message": "User deleted successfully"}, 204
    except Exception as e:
        print(e)
        return {"error": "Erro interno"}, 500       


@app.route("/v1/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    try:
        data = request.get_json()
        
        if data is None:
            return {"error": "Invalid JSON"}, 400

        missing_fields = validate_user_data(data)
        
        if len(missing_fields) > 0:
            return {"error": "Missing required fields: " + ", ".join(missing_fields)}, 400
        
        session = Session()
        user = session.query(Usuario.Usuario).filter(Usuario.Usuario.id == user_id).first()
        
        if not user:
            return {"error": "User not found"}, 404
        
        user.usuario = data["usuario"]
        user.nome = data["nome"]
        user.senha = generate_password_hash(data["senha"])
        session.commit()
        return user.to_dict(), 200
    except Exception as e:
        print(e)
        return {"error": "Erro interno"}, 500
    

@app.route("/v1/users/<int:user_id>", methods=["PATCH"])
def update_user_password(user_id):
    try:
        data = request.get_json()
        
        if data is None:
            return {"error": "Invalid JSON"}, 400

        if data.get("senha") is None:
            return {"error": "Missing required field: pwd"}, 400
        
        session = Session()
        user = session.query(Usuario.Usuario).filter(Usuario.Usuario.id == user_id).first()
        
        if not user:
            return {"error": "User not found"}, 404
        user.senha = generate_password_hash(data["senha"])
        session.commit()
        return {"message": "Password updated successfully"}, 200
    except Exception as e:
        print(e)
        return {"error": "Erro interno"}, 500