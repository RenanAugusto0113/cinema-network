from datetime import datetime
from src.model.models import Cinema, Sala, Filme, Genero, Diretor, Ator, Sessao, RegistroPublico
from src.repository.cinema_repository import CinemaRepository, SalaRepository
from src.repository.filme_repository import (
    FilmeRepository, GeneroRepository, DiretorRepository, AtorRepository
)
from src.repository.sessao_repository import SessaoRepository, RegistroPublicoRepository

class CinemaService:
    def __init__(self):
        self.cinema_repo = CinemaRepository()
        self.sala_repo = SalaRepository()

    def cadastrar_cinema(self, nome, cidade, estado, endereco, capacidade) -> Cinema:
        if not nome or not cidade or not estado or not endereco:
            raise ValueError("Todos os campos do cinema são obrigatórios.")
        if capacidade <= 0:
            raise ValueError("Capacidade deve ser maior que zero.")
        cinema = Cinema(nome, cidade, estado, endereco, capacidade)
        return self.cinema_repo.save(cinema)

    def cadastrar_sala(self, numero, capacidade, cinema_id) -> Sala:
        cinema = self.cinema_repo.find_by_id(cinema_id)
        if not cinema:
            raise ValueError(f"Cinema com id {cinema_id} não encontrado.")
        if capacidade <= 0:
            raise ValueError("Capacidade da sala deve ser maior que zero.")
        salas = self.sala_repo.find_by_cinema(cinema_id)
        if any(s.numero == numero for s in salas):
            raise ValueError(f"Sala {numero} já existe nesse cinema.")
        sala = Sala(numero, capacidade, cinema_id)
        return self.sala_repo.save(sala)

    def listar_cinemas(self) -> list[Cinema]:
        return self.cinema_repo.find_all()

    def listar_salas_do_cinema(self, cinema_id: int) -> list[Sala]:
        return self.sala_repo.find_by_cinema(cinema_id)

    def buscar_cinema_por_id(self, cinema_id: int) -> Cinema | None:
        return self.cinema_repo.find_by_id(cinema_id)


class FilmeService:
    def __init__(self):
        self.filme_repo = FilmeRepository()
        self.genero_repo = GeneroRepository()
        self.diretor_repo = DiretorRepository()
        self.ator_repo = AtorRepository()

    def cadastrar_filme(self, titulo, duracao_min, classificacao,
                        sinopse=None) -> Filme:
        if not titulo:
            raise ValueError("Título do filme é obrigatório.")
        if duracao_min <= 0:
            raise ValueError("Duração deve ser maior que zero.")
        classificacoes_validas = ["L", "10", "12", "14", "16", "18"]
        if classificacao not in classificacoes_validas:
            raise ValueError(
                f"Classificação inválida. Use: {', '.join(classificacoes_validas)}"
            )
        filme = Filme(titulo, duracao_min, classificacao, sinopse)
        return self.filme_repo.save(filme)

    def cadastrar_genero(self, nome: str) -> Genero:
        genero = Genero(nome)
        return self.genero_repo.save(genero)

    def cadastrar_diretor(self, nome: str, nacionalidade: str = None) -> Diretor:
        diretor = Diretor(nome, nacionalidade)
        return self.diretor_repo.save(diretor)

    def cadastrar_ator(self, nome: str, nacionalidade: str = None) -> Ator:
        ator = Ator(nome, nacionalidade)
        return self.ator_repo.save(ator)

    def associar_genero(self, filme_id: int, genero_id: int):
        self.filme_repo.add_genero(filme_id, genero_id)

    def associar_diretor(self, filme_id: int, diretor_id: int):
        self.filme_repo.add_diretor(filme_id, diretor_id)

    def associar_ator(self, filme_id: int, ator_id: int, personagem: str = None):
        self.filme_repo.add_ator(filme_id, ator_id, personagem)

    def listar_filmes(self) -> list[Filme]:
        return self.filme_repo.find_all()

    def listar_generos(self) -> list[Genero]:
        return self.genero_repo.find_all()

    def listar_diretores(self) -> list[Diretor]:
        return self.diretor_repo.find_all()

    def listar_atores(self) -> list[Ator]:
        return self.ator_repo.find_all()

    def buscar_filme_completo(self, filme_id: int) -> Filme | None:
        return self.filme_repo.find_by_id(filme_id)

    def filmes_em_cartaz_por_cinema(self, cinema_id: int) -> list[Filme]:
        return self.filme_repo.find_em_cartaz_por_cinema(cinema_id)

class SessaoService:
    INTERVALO_OBRIGATORIO_MIN = 30

    def __init__(self):
        self.sessao_repo = SessaoRepository()
        self.sala_repo = SalaRepository()
        self.filme_repo = FilmeRepository()

    def cadastrar_sessao(self, filme_id: int, sala_id: int,
                         data_hora: str, preco: float) -> Sessao:
        sala = self.sala_repo.find_by_id(sala_id)
        if not sala:
            raise ValueError(f"Sala {sala_id} não encontrada.")

        filme = self.filme_repo.find_by_id(filme_id)
        if not filme:
            raise ValueError(f"Filme {filme_id} não encontrado.")

        try:
            datetime.fromisoformat(data_hora)
        except ValueError:
            raise ValueError("Formato de data/hora inválido. Use: YYYY-MM-DD HH:MM")

        if preco < 0:
            raise ValueError("Preço não pode ser negativo.")

        conflito = self.sessao_repo.check_conflito(
            sala_id, data_hora, filme.duracao_min,
            self.INTERVALO_OBRIGATORIO_MIN
        )
        if conflito:
            raise ValueError(
                f"Conflito de horário: a sala já possui sessão nesse intervalo "
                f"(incluindo {self.INTERVALO_OBRIGATORIO_MIN}min de limpeza)."
            )

        sessao = Sessao(filme_id, sala_id, data_hora, preco)
        return self.sessao_repo.save(sessao)

    def listar_sessoes_por_cinema(self, cinema_id: int) -> list[dict]:
        return self.sessao_repo.find_by_cinema(cinema_id)

    def listar_todas_sessoes(self) -> list[Sessao]:
        return self.sessao_repo.find_all()

    def buscar_sessao_por_id(self, sessao_id: int) -> Sessao | None:
        return self.sessao_repo.find_by_id(sessao_id)

class RegistroPublicoService:
    def __init__(self):
        self.registro_repo = RegistroPublicoRepository()
        self.sessao_repo = SessaoRepository()
        self.sala_repo = SalaRepository()

    def registrar_publico(self, sessao_id: int, quantidade: int) -> RegistroPublico:
        sessao = self.sessao_repo.find_by_id(sessao_id)
        if not sessao:
            raise ValueError(f"Sessão {sessao_id} não encontrada.")

        if quantidade < 0:
            raise ValueError("Quantidade não pode ser negativa.")

        sala = self.sala_repo.find_by_id(sessao.sala_id)
        if quantidade > sala.capacidade:
            raise ValueError(
                f"Quantidade ({quantidade}) excede a capacidade da sala "
                f"({sala.capacidade})."
            )

        existente = self.registro_repo.find_by_sessao(sessao_id)
        if existente:
            raise ValueError(
                f"Público já registrado para a sessão {sessao_id}."
            )

        data_hoje = datetime.now().strftime("%Y-%m-%d")
        registro = RegistroPublico(sessao_id, quantidade, data_hoje)
        return self.registro_repo.save(registro)

    def total_publico_por_filme(self, filme_id: int) -> int:
        return self.registro_repo.total_por_filme(filme_id)

    def total_publico_por_cinema(self, cinema_id: int) -> int:
        return self.registro_repo.total_por_cinema(cinema_id)

    def relatorio_por_cinema(self, cinema_id: int) -> list[dict]:
        return self.registro_repo.relatorio_por_cinema(cinema_id)