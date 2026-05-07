class Ingresso:

    def __init__(self, usuario_id, sessao_id, quantidade, id=None):
        self.id = id
        self.usuario_id = usuario_id
        self.sessao_id = sessao_id
        self.quantidade = quantidade