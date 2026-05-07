from repository.usuario_repository import UsuarioRepository


class AuthService:

    def __init__(self):
        self.repository = UsuarioRepository()

    def login(self, email, senha):

        usuario = self.repository.buscar_por_email(email)

        if usuario and usuario.senha == senha:
            return usuario

        return None