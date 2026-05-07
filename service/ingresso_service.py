class IngressoService:

    def comprar_ingresso(self, sessao, quantidade):

        if quantidade <= 0:
            print("Quantidade inválida")
            return False

        if quantidade > sessao.vagas:
            print("Não há vagas suficientes")
            return False

        sessao.vagas -= quantidade

        print("Ingresso comprado com sucesso")

        return True