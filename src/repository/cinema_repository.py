from src.repository.base_repository import BaseRepository
from src.model.models import Cinema, Sala
from src.database.connection import get_connection


class CinemaRepository(BaseRepository):
    def __init__(self):
        super().__init__("cinema")

    def save(self, cinema: Cinema) -> Cinema:
        conn = get_connection()
        try:
            cursor = conn.execute(
                """INSERT INTO cinema (nome, cidade, estado, endereco, capacidade)
                   VALUES (?, ?, ?, ?, ?)""",
                (cinema.nome, cinema.cidade, cinema.estado,
                 cinema.endereco, cinema.capacidade)
            )
            conn.commit()
            cinema.id = cursor.lastrowid
            return cinema
        finally:
            conn.close()

    def find_by_id(self, id: int) -> Cinema | None:
        row = self.find_by_id_raw(id)
        return self._row_to_cinema(row) if row else None

    def find_all(self) -> list[Cinema]:
        rows = self.find_all_raw()
        return [self._row_to_cinema(r) for r in rows]

    def find_by_cidade(self, cidade: str) -> list[Cinema]:
        conn = get_connection()
        try:
            rows = conn.execute(
                "SELECT * FROM cinema WHERE cidade LIKE ?", (f"%{cidade}%",)
            ).fetchall()
            return [self._row_to_cinema(r) for r in rows]
        finally:
            conn.close()

    def _row_to_cinema(self, row) -> Cinema:
        return Cinema(
            id=row["id"],
            nome=row["nome"],
            cidade=row["cidade"],
            estado=row["estado"],
            endereco=row["endereco"],
            capacidade=row["capacidade"]
        )


class SalaRepository(BaseRepository):
    def __init__(self):
        super().__init__("sala")

    def save(self, sala: Sala) -> Sala:
        conn = get_connection()
        try:
            cursor = conn.execute(
                """INSERT INTO sala (numero, capacidade, cinema_id)
                   VALUES (?, ?, ?)""",
                (sala.numero, sala.capacidade, sala.cinema_id)
            )
            conn.commit()
            sala.id = cursor.lastrowid
            return sala
        finally:
            conn.close()

    def find_by_id(self, id: int) -> Sala | None:
        row = self.find_by_id_raw(id)
        return self._row_to_sala(row) if row else None

    def find_by_cinema(self, cinema_id: int) -> list[Sala]:
        conn = get_connection()
        try:
            rows = conn.execute(
                "SELECT * FROM sala WHERE cinema_id = ?", (cinema_id,)
            ).fetchall()
            return [self._row_to_sala(r) for r in rows]
        finally:
            conn.close()

    def _row_to_sala(self, row) -> Sala:
        return Sala(
            id=row["id"],
            numero=row["numero"],
            capacidade=row["capacidade"],
            cinema_id=row["cinema_id"]
        )