from app.controllers.sistema_biblioteca.dao.LivroDAO import LivroDAO
from app.controllers.sistema_biblioteca.models.Livro import Livro

dao = LivroDAO()

livro = Livro(
    titulo="Dom Casmurro",
    autor="Machado de Assis",
    editora="Principis",
    ano_publicacao=1899,
    quantidade=5
)

resultado = dao.inserir(livro)

print("Livro cadastrado com sucesso!")
print("ID:", resultado.id)

print("\nLista de livros:")
for livro in dao.listar():
    print(livro.id, livro.titulo, livro.autor)
    