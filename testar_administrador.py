from app.controllers.sistema_biblioteca.dao.AdministradorDAO import AdministradorDAO
from app.controllers.sistema_biblioteca.models.Administrador import Administrador

dao = AdministradorDAO()

administrador = Administrador(
    nome="Administrador Biblioteca",
    usuario="admin",
    senha="123456"
)

resultado = dao.inserir(administrador)

if resultado:
    print("Administrador cadastrado!")
    print("ID:", resultado.id)

print("\nLista de administradores:")

for admin in dao.listar():
    print(admin.id, admin.nome, admin.usuario)

print("\nTeste de autenticação:")

login = dao.autenticar("admin", "123456")

if login:
    print("Login realizado com sucesso!")
else:
    print("Usuário ou senha incorretos!")
    
