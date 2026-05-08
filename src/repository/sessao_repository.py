from src.repository.base_repository import BaseRepository
from src.model.models import Sessao, RegistroPublico
from src.database.connection import get_connection


class SessaoRepository(BaseRepository):
    def __init__(self):
        super().__init__("sessao")

    def save(self, sessao: Sessao) -> Sessao:
        conn = get_connection()
        try:
            cursor = conn.execute(
                """INSERT INTO sessao (filme_id, sala_id, data_hora, preco)
                   VALUES (?, ?, ?, ?)""",
                (sessao.filme_id, sessao.sala_id, sessao.data_hora, sessao.preco)
            )
            conn.commit()
            sessao.id = cursor.lastrowid
            return sessao
        finally:
            conn.close()

    def find_by_id(self, id: int) -> Sessao | None:
        row = self.find_by_id_raw(id)
        return self._row_to_sessao(row) if row else None

    def find_all(self) -> list[Sessao]:
        rows = self.find_all_raw()
        return [self._row_to_sessao(r) for r in rows]

    def find_by_cinema(self, cinema_id: int) -> list[dict]:
        conn = get_connection()
        try:
            rows = conn.execute("""
                SELECT s.id, s.data_hora, s.preco,
                       f.titulo AS filme_titulo, f.duracao_min,
                       sl.numero AS sala_numero, sl.capacidade,
                       c.nome AS cinema_nome
                FROM sessao s
                JOIN filme f ON f.id = s.filme_id
                JOIN sala sl ON sl.id = s.sala_id
                JOIN cinema c ON c.id = sl.cinema_id
                WHERE sl.cinema_id = ?
                ORDER BY s.data_hora
            """, (cinema_id,)).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def find_by_filme(self, filme_id: int) -> list[Sessao]:
        conn = get_connection()
        try:
            rows = conn.execute(
                "SELECT * FROM sessao WHERE filme_id = ?", (filme_id,)
            ).fetchall()
            return [self._row_to_sessao(r) for r in rows]
        finally:
            conn.close()

    def check_conflito(self, sala_id: int, data_hora: str,
                       duracao_min: int, intervalo_min: int = 30) -> bool:
        conn = get_connection()
        try:
            rows = conn.execute("""
                SELECT s.data_hora, f.duracao_min
                FROM sessao s
                JOIN filme f ON f.id = s.filme_id
                WHERE s.sala_id = ?
            """, (sala_id,)).fetchall()

            from datetime import datetime, timedelta
            nova_inicio = datetime.fromisoformat(data_hora)
            nova_fim = nova_inicio + timedelta(minutes=duracao_min + intervalo_min)

            for row in rows:
                ex_inicio = datetime.fromisoformat(row["data_hora"])
                ex_fim = ex_inicio + timedelta(
                    minutes=row["duracao_min"] + intervalo_min
                )
                if nova_inicio < ex_fim and nova_fim > ex_inicio:
                    return True
            return False
        finally:
            conn.close()

    def _row_to_sessao(self, row) -> Sessao:
        return Sessao(
            id=row["id"],
            filme_id=row["filme_id"],
            sala_id=row["sala_id"],
            data_hora=row["data_hora"],
            preco=row["preco"]
        )


class RegistroPublicoRepository(BaseRepository):
    def __init__(self):
        super().__init__("registro_publico")

    def save(self, registro: RegistroPublico) -> RegistroPublico:
        conn = get_connection()
        try:
            cursor = conn.execute(
                """INSERT INTO registro_publico (sessao_id, quantidade, data_registro)
                   VALUES (?, ?, ?)""",
                (registro.sessao_id, registro.quantidade, registro.data_registro)
            )
            conn.commit()
            registro.id = cursor.lastrowid
            return registro
        finally:
            conn.close()

    def find_by_sessao(self, sessao_id: int) -> RegistroPublico | None:
        conn = get_connection()
        try:
            row = conn.execute(
                "SELECT * FROM registro_publico WHERE sessao_id = ?", (sessao_id,)
            ).fetchone()
            return self._row_to_registro(row) if row else None
        finally:
            conn.close()

    def total_por_filme(self, filme_id: int) -> int:
        conn = get_connection()
        try:
            result = conn.execute("""
                SELECT COALESCE(SUM(rp.quantidade), 0) AS total
                FROM registro_publico rp
                JOIN sessao s ON s.id = rp.sessao_id
                WHERE s.filme_id = ?
            """, (filme_id,)).fetchone()
            return result["total"] if result else 0
        finally:
            conn.close()

    def total_por_cinema(self, cinema_id: int) -> int:
        conn = get_connection()
        try:
            result = conn.execute("""
                SELECT COALESCE(SUM(rp.quantidade), 0) AS total
                FROM registro_publico rp
                JOIN sessao s ON s.id = rp.sessao_id
                JOIN sala sl ON sl.id = s.sala_id
                WHERE sl.cinema_id = ?
            """, (cinema_id,)).fetchone()
            return result["total"] if result else 0
        finally:
            conn.close()

    def relatorio_por_cinema(self, cinema_id: int) -> list[dict]:
        conn = get_connection()
        try:
            rows = conn.execute("""
                SELECT f.titulo, s.data_hora, sl.numero AS sala,
                       rp.quantidade, sl.capacidade,
                       ROUND(rp.quantidade * 100.0 / sl.capacidade, 1) AS ocupacao_pct
                FROM registro_publico rp
                JOIN sessao s ON s.id = rp.sessao_id
                JOIN filme f ON f.id = s.filme_id
                JOIN sala sl ON sl.id = s.sala_id
                WHERE sl.cinema_id = ?
                ORDER BY s.data_hora DESC
            """, (cinema_id,)).fetchall()
            return [dict(r) for r in rows]
        finally:
            conn.close()

    def _row_to_registro(self, row) -> RegistroPublico:
        return RegistroPublico(
            id=row["id"],
            sessao_id=row["sessao_id"],
            quantidade=row["quantidade"],
            data_registro=row["data_registro"]
        )