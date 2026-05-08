import sys
import os

# Garante que o diretório raiz do projeto esteja no path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/..")

from src.database.connection import init_db
from src.view.views import CinemaView, FilmeView, SessaoView, PublicoView


def menu_principal():
    cinema_view = CinemaView()
    filme_view = FilmeView()
    sessao_view = SessaoView()
    publico_view = PublicoView()

    while True:
        print()
        print("═" * 55)
        print("   🎬  SISTEMA DE GESTÃO DE REDE DE CINEMAS")
        print("═" * 55)
        print("  1. Cinemas & Salas")
        print("  2. Filmes")
        print("  3. Sessões")
        print("  4. Registro de Público & Relatórios")
        print("  0. Sair")
        print("─" * 55)
        op = input("  Opção: ").strip()

        if op == "1":
            cinema_view.menu()
        elif op == "2":
            filme_view.menu()
        elif op == "3":
            sessao_view.menu()
        elif op == "4":
            publico_view.menu()
        elif op == "0":
            print("\n  Até logo! 👋\n")
            break
        else:
            print("\n  ❌ Opção inválida.\n")


if __name__ == "__main__":
    init_db()
    menu_principal()