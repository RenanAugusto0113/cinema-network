from src.repository.base_repository import BaseRepository
from src.model.models import Filme, Genero, Diretor, Ator
from src.database.connection import get_connection


class FilmeRepository(BaseRepository):
    def __init__(self):
        super().__init__("filme")

    def save(self, filme: Filme) -> Filme:
        conn = get_connection()
        try:
            cursor = conn.execute(
                """INSERT INTO filme (titulo, duracao_min, classificacao, sinopse)
                   VALUES (?, ?, ?, ?)""",
                (filme.titulo, filme.duracao_min, filme.classificacao, filme.sinopse)
            )
            conn.commit()
            filme.id = cursor.lastrowid
            return filme
        finally:
            conn.close()

    def find_by_id(self, id: int) -> Filme | None:
        row = self.find_by_id_raw(id)
        if not row:
            return None
        filme = self._row_to_filme(row)
        filme.generos = self.find_generos(id)
        filme.diretores = self.find_diretores(id)
        filme.atores = self.find_atores(id)
        return filme

    def find_all(self) -> list[Filme]:
        rows = self.find_all_raw()
        return [self._row_to_filme(r) for r in rows]

    def find_em_cartaz_por_cinema(self, cinema_id: int) -> list[Filme]:
        conn = get_connection()
        try:
            rows = conn.execute("""
                SELECT DISTINCT f.*
                FROM filme f
                JOIN sessao s ON s.filme_id = f.id
                JOIN sala sl ON sl.id = s.sala_id
                WHERE sl.cinema_id = ?
            """, (cinema_id,)).fetchall()
            return [self._row_to_filme(r) for r in rows]
        finally:
            conn.close()

    def find_generos(self, filme_id: int) -> list[Genero]:
        conn = get_connection()
        try:
            rows = conn.execute("""
                SELECT g.* FROM genero g
                JOIN filme_genero fg ON fg.genero_id = g.id
                WHERE fg.filme_id = ?
            """, (filme_id,)).fetchall()
            return [Genero(id=r["id"], nome=r["nome"]) for r in rows]
        finally:
            conn.close()

    def find_diretores(self, filme_id: int) -> list[Diretor]:
        conn = get_connection()
        try:
            rows = conn.execute("""
                SELECT d.* FROM diretor d
                JOIN filme_diretor fd ON fd.diretor_id = d.id
                WHERE fd.filme_id = ?
            """, (filme_id,)).fetchall()
            return [Diretor(id=r["id"], nome=r["nome"],
                           nacionalidade=r["nacionalidade"]) for r in rows]
        finally:
            conn.close()

    def find_atores(self, filme_id: int) -> list[Ator]:
        conn = get_connection()
        try:
            rows = conn.execute("""
                SELECT a.*, fa.personagem FROM ator a
                JOIN filme_ator fa ON fa.ator_id = a.id
                WHERE fa.filme_id = ?
            """, (filme_id,)).fetchall()
            return [Ator(id=r["id"], nome=r["nome"],
                        nacionalidade=r["nacionalidade"]) for r in rows]
        finally:
            conn.close()

    def add_genero(self, filme_id: int, genero_id: int):
        conn = get_connection()
        try:
            conn.execute(
                "INSERT OR IGNORE INTO filme_genero VALUES (?, ?)",
                (filme_id, genero_id)
            )
            conn.commit()
        finally:
            conn.close()

    def add_diretor(self, filme_id: int, diretor_id: int):
        conn = get_connection()
        try:
            conn.execute(
                "INSERT OR IGNORE INTO filme_diretor VALUES (?, ?)",
                (filme_id, diretor_id)
            )
            conn.commit()
        finally:
            conn.close()

    def add_ator(self, filme_id: int, ator_id: int, personagem: str = None):
        conn = get_connection()
        try:
            conn.execute(
                "INSERT OR IGNORE INTO filme_ator VALUES (?, ?, ?)",
                (filme_id, ator_id, personagem)
            )
            conn.commit()
        finally:
            conn.close()

    def _row_to_filme(self, row) -> Filme:
        return Filme(
            id=row["id"],
            titulo=row["titulo"],
            duracao_min=row["duracao_min"],
            classificacao=row["classificacao"],
            sinopse=row["sinopse"]
        )


class GeneroRepository(BaseRepository):
    def __init__(self):
        super().__init__("genero")

    def save(self, genero: Genero) -> Genero:
        conn = get_connection()
        try:
            cursor = conn.execute(
                "INSERT INTO genero (nome) VALUES (?)", (genero.nome,)
            )
            conn.commit()
            genero.id = cursor.lastrowid
            return genero
        finally:
            conn.close()

    def find_by_id(self, id: int) -> Genero | None:
        row = self.find_by_id_raw(id)
        return Genero(id=row["id"], nome=row["nome"]) if row else None

    def find_all(self) -> list[Genero]:
        rows = self.find_all_raw()
        return [Genero(id=r["id"], nome=r["nome"]) for r in rows]


class DiretorRepository(BaseRepository):
    def __init__(self):
        super().__init__("diretor")

    def save(self, diretor: Diretor) -> Diretor:
        conn = get_connection()
        try:
            cursor = conn.execute(
                "INSERT INTO diretor (nome, nacionalidade) VALUES (?, ?)",
                (diretor.nome, diretor.nacionalidade)
            )
            conn.commit()
            diretor.id = cursor.lastrowid
            return diretor
        finally:
            conn.close()

    def find_all(self) -> list[Diretor]:
        rows = self.find_all_raw()
        return [Diretor(id=r["id"], nome=r["nome"],
                       nacionalidade=r["nacionalidade"]) for r in rows]


class AtorRepository(BaseRepository):
    def __init__(self):
        super().__init__("ator")

    def save(self, ator: Ator) -> Ator:
        conn = get_connection()
        try:
            cursor = conn.execute(
                "INSERT INTO ator (nome, nacionalidade) VALUES (?, ?)",
                (ator.nome, ator.nacionalidade)
            )
            conn.commit()
            ator.id = cursor.lastrowid
            return ator
        finally:
            conn.close()

    def find_all(self) -> list[Ator]:
        rows = self.find_all_raw()
        return [Ator(id=r["id"], nome=r["nome"],
                    nacionalidade=r["nacionalidade"]) for r in rows]