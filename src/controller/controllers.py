from src.service.services import (
    CinemaService, FilmeService, SessaoService, RegistroPublicoService
)


class CinemaController:
    def __init__(self):
        self.service = CinemaService()

    def cadastrar_cinema(self, dados: dict) -> dict:
        try:
            cinema = self.service.cadastrar_cinema(
                nome=dados["nome"],
                cidade=dados["cidade"],
                estado=dados["estado"],
                endereco=dados["endereco"],
                capacidade=int(dados["capacidade"])
            )
            return {"sucesso": True, "mensagem": "Cinema cadastrado!", "dados": cinema}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e), "dados": None}

    def cadastrar_sala(self, dados: dict) -> dict:
        try:
            sala = self.service.cadastrar_sala(
                numero=int(dados["numero"]),
                capacidade=int(dados["capacidade"]),
                cinema_id=int(dados["cinema_id"])
            )
            return {"sucesso": True, "mensagem": "Sala cadastrada!", "dados": sala}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e), "dados": None}

    def listar_cinemas(self) -> dict:
        cinemas = self.service.listar_cinemas()
        return {"sucesso": True, "dados": cinemas}

    def listar_salas(self, cinema_id: int) -> dict:
        salas = self.service.listar_salas_do_cinema(cinema_id)
        return {"sucesso": True, "dados": salas}


class FilmeController:
    def __init__(self):
        self.service = FilmeService()

    def cadastrar_filme(self, dados: dict) -> dict:
        try:
            filme = self.service.cadastrar_filme(
                titulo=dados["titulo"],
                duracao_min=int(dados["duracao_min"]),
                classificacao=dados["classificacao"],
                sinopse=dados.get("sinopse")
            )
            return {"sucesso": True, "mensagem": "Filme cadastrado!", "dados": filme}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e), "dados": None}

    def cadastrar_genero(self, dados: dict) -> dict:
        try:
            genero = self.service.cadastrar_genero(dados["nome"])
            return {"sucesso": True, "mensagem": "Gênero cadastrado!", "dados": genero}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e), "dados": None}

    def cadastrar_diretor(self, dados: dict) -> dict:
        try:
            diretor = self.service.cadastrar_diretor(
                nome=dados["nome"],
                nacionalidade=dados.get("nacionalidade")
            )
            return {"sucesso": True, "mensagem": "Diretor cadastrado!", "dados": diretor}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e), "dados": None}

    def cadastrar_ator(self, dados: dict) -> dict:
        try:
            ator = self.service.cadastrar_ator(
                nome=dados["nome"],
                nacionalidade=dados.get("nacionalidade")
            )
            return {"sucesso": True, "mensagem": "Ator cadastrado!", "dados": ator}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e), "dados": None}

    def associar_genero(self, dados: dict) -> dict:
        try:
            self.service.associar_genero(
                int(dados["filme_id"]), int(dados["genero_id"])
            )
            return {"sucesso": True, "mensagem": "Gênero associado ao filme!"}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e)}

    def associar_diretor(self, dados: dict) -> dict:
        try:
            self.service.associar_diretor(
                int(dados["filme_id"]), int(dados["diretor_id"])
            )
            return {"sucesso": True, "mensagem": "Diretor associado ao filme!"}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e)}

    def associar_ator(self, dados: dict) -> dict:
        try:
            self.service.associar_ator(
                int(dados["filme_id"]),
                int(dados["ator_id"]),
                dados.get("personagem")
            )
            return {"sucesso": True, "mensagem": "Ator associado ao filme!"}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e)}

    def listar_filmes(self) -> dict:
        return {"sucesso": True, "dados": self.service.listar_filmes()}

    def listar_generos(self) -> dict:
        return {"sucesso": True, "dados": self.service.listar_generos()}

    def listar_diretores(self) -> dict:
        return {"sucesso": True, "dados": self.service.listar_diretores()}

    def listar_atores(self) -> dict:
        return {"sucesso": True, "dados": self.service.listar_atores()}

    def detalhar_filme(self, filme_id: int) -> dict:
        filme = self.service.buscar_filme_completo(filme_id)
        if not filme:
            return {"sucesso": False, "mensagem": "Filme não encontrado.", "dados": None}
        return {"sucesso": True, "dados": filme}

    def filmes_em_cartaz(self, cinema_id: int) -> dict:
        filmes = self.service.filmes_em_cartaz_por_cinema(cinema_id)
        return {"sucesso": True, "dados": filmes}


class SessaoController:
    def __init__(self):
        self.service = SessaoService()

    def cadastrar_sessao(self, dados: dict) -> dict:
        try:
            sessao = self.service.cadastrar_sessao(
                filme_id=int(dados["filme_id"]),
                sala_id=int(dados["sala_id"]),
                data_hora=dados["data_hora"],
                preco=float(dados["preco"])
            )
            return {"sucesso": True, "mensagem": "Sessão cadastrada!", "dados": sessao}
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e), "dados": None}

    def listar_sessoes_cinema(self, cinema_id: int) -> dict:
        sessoes = self.service.listar_sessoes_por_cinema(cinema_id)
        return {"sucesso": True, "dados": sessoes}


class RegistroPublicoController:
    def __init__(self):
        self.service = RegistroPublicoService()

    def registrar_publico(self, dados: dict) -> dict:
        try:
            registro = self.service.registrar_publico(
                sessao_id=int(dados["sessao_id"]),
                quantidade=int(dados["quantidade"])
            )
            return {
                "sucesso": True,
                "mensagem": "Público registrado com sucesso!",
                "dados": registro
            }
        except (ValueError, KeyError) as e:
            return {"sucesso": False, "mensagem": str(e), "dados": None}

    def total_por_filme(self, filme_id: int) -> dict:
        total = self.service.total_publico_por_filme(filme_id)
        return {"sucesso": True, "dados": {"total": total}}

    def total_por_cinema(self, cinema_id: int) -> dict:
        total = self.service.total_publico_por_cinema(cinema_id)
        return {"sucesso": True, "dados": {"total": total}}

    def relatorio_cinema(self, cinema_id: int) -> dict:
        relatorio = self.service.relatorio_por_cinema(cinema_id)
        return {"sucesso": True, "dados": relatorio}