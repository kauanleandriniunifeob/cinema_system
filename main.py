from database.connection import conectar

from controller.auth_controller import AuthController
from controller.filme_controller import FilmeController


def criar_tabelas():

    conn = conectar()
    cursor = conn.cursor()

    # TABELA USUARIO
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuario(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        email TEXT,
        senha TEXT,
        tipo TEXT
    )
    """)

    # TABELA FILME
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS filme(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        duracao INTEGER,
        genero TEXT
    )
    """)

    conn.commit()
    conn.close()


def menu():

    auth_controller = AuthController()
    filme_controller = FilmeController()

    while True:

        print("\n=== REDE DE CINEMAS ===")
        print("1 - Login")
        print("2 - Cadastrar Filme")
        print("3 - Listar Filmes")
        print("0 - Sair")

        opcao = input("Escolha: ")

        # LOGIN
        if opcao == "1":

            usuario = auth_controller.login()

            if usuario:
                print("Login realizado com sucesso!")

        # CADASTRAR FILME
        elif opcao == "2":

            filme_controller.cadastrar_filme()

        # LISTAR FILMES
        elif opcao == "3":

            filme_controller.listar_filmes()

        # SAIR
        elif opcao == "0":

            print("Sistema encerrado.")
            break

        else:
            print("Opção inválida")


criar_tabelas()
menu()