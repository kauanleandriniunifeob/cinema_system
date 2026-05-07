from service.auth_service import AuthService


class AuthController:

    def __init__(self):
        self.service = AuthService()

    def login(self):

        email = input("Email: ")
        senha = input("Senha: ")

        usuario = self.service.login(email, senha)

        if usuario:
            print(f"Bem-vindo {usuario.nome}")
            return usuario

        print("Login inválido")
        return None