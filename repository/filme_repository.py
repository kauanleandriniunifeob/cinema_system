from database.connection import conectar
from model.filme import Filme


class FilmeRepository:

    def salvar(self, filme):

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO filme(titulo, duracao, genero)
            VALUES (?, ?, ?)
            """,
            (
                filme.titulo,
                filme.duracao,
                filme.genero
            )
        )

        conn.commit()
        conn.close()

    def listar(self):

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM filme")

        dados = cursor.fetchall()

        filmes = []

        for linha in dados:

            filme = Filme(
                id=linha[0],
                titulo=linha[1],
                duracao=linha[2],
                genero=linha[3]
            )

            filmes.append(filme)

        conn.close()

        return filmes