from service.filme_service import FilmeService
from model.filme import Filme


class FilmeController:

    def __init__(self):
        self.service = FilmeService()

    def cadastrar_filme(self):

        titulo = input("Título: ")
        duracao = int(input("Duração: "))
        genero = input("Gênero: ")

        filme = Filme(
            titulo=titulo,
            duracao=duracao,
            genero=genero
        )

        self.service.cadastrar_filme(filme)

        print("Filme cadastrado com sucesso!")

    def listar_filmes(self):

        filmes = self.service.listar_filmes()

        print("\n=== FILMES ===")

        for filme in filmes:

            print(
                f"{filme.id} | "
                f"{filme.titulo} | "
                f"{filme.duracao} min | "
                f"{filme.genero}"
            )