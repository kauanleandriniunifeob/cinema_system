from database.connection import conectar
from model.usuario import Usuario


class UsuarioRepository:

    def buscar_por_email(self, email):

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM usuario WHERE email = ?",
            (email,)
        )

        dado = cursor.fetchone()

        conn.close()

        if dado:

            return Usuario(
                id=dado[0],
                nome=dado[1],
                email=dado[2],
                senha=dado[3],
                tipo=dado[4]
            )

        return None