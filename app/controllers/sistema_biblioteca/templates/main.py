from models.Conexao import engine

try:
    conexao = engine.connect()
    print("Conexão com MySQL realizada com sucesso!")
    conexao.close()
except Exception as erro:
    print("Erro ao conectar:", erro)
