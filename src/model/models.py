class Cinema:
    def __init__(self, nome, cidade, estado, endereco, capacidade, id=None):
        self.id = id
        self.nome = nome
        self.cidade = cidade
        self.estado = estado
        self.endereco = endereco
        self.capacidade = capacidade

    def __repr__(self):
        return f"Cinema(id={self.id}, nome={self.nome}, cidade={self.cidade}/{self.estado})"


class Sala:
    def __init__(self, numero, capacidade, cinema_id, id=None):
        self.id = id
        self.numero = numero
        self.capacidade = capacidade
        self.cinema_id = cinema_id

    def __repr__(self):
        return f"Sala(id={self.id}, numero={self.numero}, cinema_id={self.cinema_id})"


class Genero:
    def __init__(self, nome, id=None):
        self.id = id
        self.nome = nome

    def __repr__(self):
        return f"Genero(id={self.id}, nome={self.nome})"


class Diretor:
    def __init__(self, nome, nacionalidade=None, id=None):
        self.id = id
        self.nome = nome
        self.nacionalidade = nacionalidade

    def __repr__(self):
        return f"Diretor(id={self.id}, nome={self.nome})"


class Ator:
    def __init__(self, nome, nacionalidade=None, id=None):
        self.id = id
        self.nome = nome
        self.nacionalidade = nacionalidade

    def __repr__(self):
        return f"Ator(id={self.id}, nome={self.nome})"


class Filme:
    def __init__(self, titulo, duracao_min, classificacao, sinopse=None, id=None):
        self.id = id
        self.titulo = titulo
        self.duracao_min = duracao_min
        self.classificacao = classificacao
        self.sinopse = sinopse
        self.generos = []
        self.diretores = []
        self.atores = []

    def __repr__(self):
        return f"Filme(id={self.id}, titulo={self.titulo}, duracao={self.duracao_min}min)"


class Sessao:
    def __init__(self, filme_id, sala_id, data_hora, preco, id=None):
        self.id = id
        self.filme_id = filme_id
        self.sala_id = sala_id
        self.data_hora = data_hora
        self.preco = preco

    def __repr__(self):
        return f"Sessao(id={self.id}, filme_id={self.filme_id}, data_hora={self.data_hora})"


class RegistroPublico:
    def __init__(self, sessao_id, quantidade, data_registro, id=None):
        self.id = id
        self.sessao_id = sessao_id
        self.quantidade = quantidade
        self.data_registro = data_registro

    def __repr__(self):
        return (f"RegistroPublico(id={self.id}, "
                f"sessao_id={self.sessao_id}, quantidade={self.quantidade})")