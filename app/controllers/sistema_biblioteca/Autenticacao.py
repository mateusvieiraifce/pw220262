
import jwt
from functools import wraps
from flask import request, jsonify, current_app


def token_obrigatorio(funcao):
    @wraps(funcao)
    def decorada(*args, **kwargs):

        token = request.headers.get("Authorization")

        if not token:
            return jsonify({"erro": "Token não informado"}), 401

        try:
            if token.startswith("Bearer "):
                token = token.split(" ", 1)[1]

            dados = jwt.decode(
                token,
                current_app.config.get("JWT_SECRET", current_app.secret_key),
                algorithms=["HS256"]
            )

            request.administrador_id = dados["administrador_id"]

        except jwt.ExpiredSignatureError:
            return jsonify({"erro": "Token expirado"}), 401

        except jwt.InvalidTokenError:
            return jsonify({"erro": "Token inválido"}), 401

        return funcao(*args, **kwargs)

    return decorada
