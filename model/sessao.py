class Sessao:

    def __init__(self, filme_id, horario, vagas, id=None):
        self.id = id
        self.filme_id = filme_id
        self.horario = horario
        self.vagas = vagas