import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', '..', 'database', 'cinema.db')

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""
        CREATE TABLE IF NOT EXISTS cinema (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            cidade TEXT NOT NULL,
            estado TEXT NOT NULL,
            endereco TEXT NOT NULL,
            capacidade INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS sala (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero INTEGER NOT NULL,
            capacidade INTEGER NOT NULL,
            cinema_id INTEGER NOT NULL,
            FOREIGN KEY (cinema_id) REFERENCES cinema(id)
        );

        CREATE TABLE IF NOT EXISTS genero (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE
        );

        CREATE TABLE IF NOT EXISTS diretor (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            nacionalidade TEXT
        );

        CREATE TABLE IF NOT EXISTS ator (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            nacionalidade TEXT
        );

        CREATE TABLE IF NOT EXISTS filme (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            duracao_min INTEGER NOT NULL,
            classificacao TEXT NOT NULL,
            sinopse TEXT
        );

        CREATE TABLE IF NOT EXISTS filme_genero (
            filme_id INTEGER NOT NULL,
            genero_id INTEGER NOT NULL,
            PRIMARY KEY (filme_id, genero_id),
            FOREIGN KEY (filme_id) REFERENCES filme(id),
            FOREIGN KEY (genero_id) REFERENCES genero(id)
        );

        CREATE TABLE IF NOT EXISTS filme_diretor (
            filme_id INTEGER NOT NULL,
            diretor_id INTEGER NOT NULL,
            PRIMARY KEY (filme_id, diretor_id),
            FOREIGN KEY (filme_id) REFERENCES filme(id),
            FOREIGN KEY (diretor_id) REFERENCES diretor(id)
        );

        CREATE TABLE IF NOT EXISTS filme_ator (
            filme_id INTEGER NOT NULL,
            ator_id INTEGER NOT NULL,
            personagem TEXT,
            PRIMARY KEY (filme_id, ator_id),
            FOREIGN KEY (filme_id) REFERENCES filme(id),
            FOREIGN KEY (ator_id) REFERENCES ator(id)
        );

        CREATE TABLE IF NOT EXISTS sessao (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filme_id INTEGER NOT NULL,
            sala_id INTEGER NOT NULL,
            data_hora TEXT NOT NULL,
            preco REAL NOT NULL,
            FOREIGN KEY (filme_id) REFERENCES filme(id),
            FOREIGN KEY (sala_id) REFERENCES sala(id)
        );

        CREATE TABLE IF NOT EXISTS registro_publico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sessao_id INTEGER NOT NULL UNIQUE,
            quantidade INTEGER NOT NULL,
            data_registro TEXT NOT NULL,
            FOREIGN KEY (sessao_id) REFERENCES sessao(id)
        );
    """)

    conn.commit()
    conn.close()
    print("Banco de dados inicializado com sucesso.")