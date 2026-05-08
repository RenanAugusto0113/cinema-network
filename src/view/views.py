from src.controller.controllers import (
    CinemaController, FilmeController, SessaoController, RegistroPublicoController
)


def linha(char="─", n=55):
    print(char * n)


def cabecalho(titulo):
    linha()
    print(f"  {titulo}")
    linha()


def sucesso(msg):
    print(f"\n  ✅ {msg}")


def erro(msg):
    print(f"\n  ❌ {msg}")


def info(msg):
    print(f"  ℹ  {msg}")

class CinemaView:
    def __init__(self):
        self.ctrl = CinemaController()

    def menu(self):
        while True:
            cabecalho("CINEMAS & SALAS")
            print("  1. Cadastrar cinema")
            print("  2. Cadastrar sala")
            print("  3. Listar cinemas")
            print("  4. Listar salas de um cinema")
            print("  0. Voltar")
            linha()
            op = input("  Opção: ").strip()

            if op == "1":
                self.cadastrar_cinema()
            elif op == "2":
                self.cadastrar_sala()
            elif op == "3":
                self.listar_cinemas()
            elif op == "4":
                self.listar_salas()
            elif op == "0":
                break
            else:
                erro("Opção inválida.")

    def cadastrar_cinema(self):
        cabecalho("CADASTRAR CINEMA")
        dados = {
            "nome": input("  Nome: "),
            "cidade": input("  Cidade: "),
            "estado": input("  Estado (UF): "),
            "endereco": input("  Endereço: "),
            "capacidade": input("  Capacidade total: "),
        }
        res = self.ctrl.cadastrar_cinema(dados)
        if res["sucesso"]:
            sucesso(f"{res['mensagem']} (ID: {res['dados'].id})")
        else:
            erro(res["mensagem"])

    def cadastrar_sala(self):
        cabecalho("CADASTRAR SALA")
        self.listar_cinemas(silencioso=True)
        dados = {
            "cinema_id": input("  ID do cinema: "),
            "numero": input("  Número da sala: "),
            "capacidade": input("  Capacidade (lugares): "),
        }
        res = self.ctrl.cadastrar_sala(dados)
        if res["sucesso"]:
            sucesso(f"{res['mensagem']} (ID: {res['dados'].id})")
        else:
            erro(res["mensagem"])

    def listar_cinemas(self, silencioso=False):
        if not silencioso:
            cabecalho("CINEMAS CADASTRADOS")
        res = self.ctrl.listar_cinemas()
        cinemas = res["dados"]
        if not cinemas:
            info("Nenhum cinema cadastrado.")
            return
        for c in cinemas:
            print(f"  [{c.id}] {c.nome} – {c.cidade}/{c.estado}")
            print(f"      Endereço: {c.endereco} | Cap.: {c.capacidade}")
        linha()

    def listar_salas(self):
        cabecalho("SALAS DO CINEMA")
        self.listar_cinemas(silencioso=True)
        try:
            cinema_id = int(input("  ID do cinema: "))
        except ValueError:
            erro("ID inválido.")
            return
        res = self.ctrl.listar_salas(cinema_id)
        salas = res["dados"]
        if not salas:
            info("Nenhuma sala cadastrada para este cinema.")
            return
        for s in salas:
            print(f"  Sala {s.numero} (ID: {s.id}) – {s.capacidade} lugares")

class FilmeView:
    def __init__(self):
        self.ctrl = FilmeController()

    def menu(self):
        while True:
            cabecalho("FILMES")
            print("  1. Cadastrar filme")
            print("  2. Cadastrar gênero")
            print("  3. Cadastrar diretor")
            print("  4. Cadastrar ator")
            print("  5. Associar gênero a filme")
            print("  6. Associar diretor a filme")
            print("  7. Associar ator a filme")
            print("  8. Listar filmes")
            print("  9. Ver detalhes de um filme")
            print("  0. Voltar")
            linha()
            op = input("  Opção: ").strip()

            if op == "1":
                self.cadastrar_filme()
            elif op == "2":
                self.cadastrar_genero()
            elif op == "3":
                self.cadastrar_diretor()
            elif op == "4":
                self.cadastrar_ator()
            elif op == "5":
                self.associar_genero()
            elif op == "6":
                self.associar_diretor()
            elif op == "7":
                self.associar_ator()
            elif op == "8":
                self.listar_filmes()
            elif op == "9":
                self.detalhar_filme()
            elif op == "0":
                break
            else:
                erro("Opção inválida.")

    def cadastrar_filme(self):
        cabecalho("CADASTRAR FILME")
        print("  Classificações: L, 10, 12, 14, 16, 18")
        dados = {
            "titulo": input("  Título: "),
            "duracao_min": input("  Duração (min): "),
            "classificacao": input("  Classificação: "),
            "sinopse": input("  Sinopse (opcional): ") or None,
        }
        res = self.ctrl.cadastrar_filme(dados)
        if res["sucesso"]:
            sucesso(f"{res['mensagem']} (ID: {res['dados'].id})")
        else:
            erro(res["mensagem"])

    def cadastrar_genero(self):
        cabecalho("CADASTRAR GÊNERO")
        dados = {"nome": input("  Nome do gênero: ")}
        res = self.ctrl.cadastrar_genero(dados)
        sucesso(res["mensagem"]) if res["sucesso"] else erro(res["mensagem"])

    def cadastrar_diretor(self):
        cabecalho("CADASTRAR DIRETOR")
        dados = {
            "nome": input("  Nome: "),
            "nacionalidade": input("  Nacionalidade (opcional): ") or None,
        }
        res = self.ctrl.cadastrar_diretor(dados)
        sucesso(res["mensagem"]) if res["sucesso"] else erro(res["mensagem"])

    def cadastrar_ator(self):
        cabecalho("CADASTRAR ATOR")
        dados = {
            "nome": input("  Nome: "),
            "nacionalidade": input("  Nacionalidade (opcional): ") or None,
        }
        res = self.ctrl.cadastrar_ator(dados)
        sucesso(res["mensagem"]) if res["sucesso"] else erro(res["mensagem"])

    def associar_genero(self):
        cabecalho("ASSOCIAR GÊNERO")
        self.listar_filmes(silencioso=True)
        print()
        res_g = self.ctrl.listar_generos()
        for g in res_g["dados"]:
            print(f"  [{g.id}] {g.nome}")
        linha()
        dados = {
            "filme_id": input("  ID do filme: "),
            "genero_id": input("  ID do gênero: "),
        }
        res = self.ctrl.associar_genero(dados)
        sucesso(res["mensagem"]) if res["sucesso"] else erro(res["mensagem"])

    def associar_diretor(self):
        cabecalho("ASSOCIAR DIRETOR")
        self.listar_filmes(silencioso=True)
        print()
        res_d = self.ctrl.listar_diretores()
        for d in res_d["dados"]:
            print(f"  [{d.id}] {d.nome}")
        linha()
        dados = {
            "filme_id": input("  ID do filme: "),
            "diretor_id": input("  ID do diretor: "),
        }
        res = self.ctrl.associar_diretor(dados)
        sucesso(res["mensagem"]) if res["sucesso"] else erro(res["mensagem"])

    def associar_ator(self):
        cabecalho("ASSOCIAR ATOR")
        self.listar_filmes(silencioso=True)
        print()
        res_a = self.ctrl.listar_atores()
        for a in res_a["dados"]:
            print(f"  [{a.id}] {a.nome}")
        linha()
        dados = {
            "filme_id": input("  ID do filme: "),
            "ator_id": input("  ID do ator: "),
            "personagem": input("  Personagem (opcional): ") or None,
        }
        res = self.ctrl.associar_ator(dados)
        sucesso(res["mensagem"]) if res["sucesso"] else erro(res["mensagem"])

    def listar_filmes(self, silencioso=False):
        if not silencioso:
            cabecalho("FILMES CADASTRADOS")
        res = self.ctrl.listar_filmes()
        filmes = res["dados"]
        if not filmes:
            info("Nenhum filme cadastrado.")
            return
        for f in filmes:
            print(f"  [{f.id}] {f.titulo} | {f.duracao_min}min | {f.classificacao}")
        linha()

    def detalhar_filme(self):
        cabecalho("DETALHAR FILME")
        self.listar_filmes(silencioso=True)
        try:
            filme_id = int(input("  ID do filme: "))
        except ValueError:
            erro("ID inválido.")
            return
        res = self.ctrl.detalhar_filme(filme_id)
        if not res["sucesso"]:
            erro(res["mensagem"])
            return
        f = res["dados"]
        cabecalho(f"  {f.titulo}")
        print(f"  Duração: {f.duracao_min} min | Classificação: {f.classificacao}")
        if f.sinopse:
            print(f"  Sinopse: {f.sinopse}")
        print(f"  Gêneros: {', '.join(g.nome for g in f.generos) or '–'}")
        print(f"  Diretores: {', '.join(d.nome for d in f.diretores) or '–'}")
        print(f"  Elenco: {', '.join(a.nome for a in f.atores) or '–'}")

class SessaoView:
    def __init__(self):
        self.ctrl = SessaoController()
        self.cinema_ctrl = CinemaController()
        self.filme_ctrl = FilmeController()

    def menu(self):
        while True:
            cabecalho("SESSÕES")
            print("  1. Cadastrar sessão")
            print("  2. Listar sessões de um cinema")
            print("  0. Voltar")
            linha()
            op = input("  Opção: ").strip()

            if op == "1":
                self.cadastrar_sessao()
            elif op == "2":
                self.listar_sessoes_cinema()
            elif op == "0":
                break
            else:
                erro("Opção inválida.")

    def cadastrar_sessao(self):
        cabecalho("CADASTRAR SESSÃO")
        res_f = self.filme_ctrl.listar_filmes()
        print("  FILMES:")
        for f in res_f["dados"]:
            print(f"    [{f.id}] {f.titulo} ({f.duracao_min}min)")
        print()
        res_c = self.cinema_ctrl.listar_cinemas()
        print("  CINEMAS:")
        for c in res_c["dados"]:
            print(f"    [{c.id}] {c.nome} – {c.cidade}/{c.estado}")
        linha()
        print("  Formato data/hora: YYYY-MM-DD HH:MM  (ex: 2025-06-15 19:30)")
        linha()
        dados = {
            "filme_id": input("  ID do filme: "),
            "sala_id": input("  ID da sala: "),
            "data_hora": input("  Data e hora: "),
            "preco": input("  Preço (R$): "),
        }
        res = self.ctrl.cadastrar_sessao(dados)
        if res["sucesso"]:
            sucesso(f"{res['mensagem']} (ID: {res['dados'].id})")
        else:
            erro(res["mensagem"])

    def listar_sessoes_cinema(self):
        cabecalho("SESSÕES POR CINEMA")
        res_c = self.cinema_ctrl.listar_cinemas()
        for c in res_c["dados"]:
            print(f"  [{c.id}] {c.nome}")
        linha()
        try:
            cinema_id = int(input("  ID do cinema: "))
        except ValueError:
            erro("ID inválido.")
            return
        res = self.ctrl.listar_sessoes_cinema(cinema_id)
        sessoes = res["dados"]
        if not sessoes:
            info("Nenhuma sessão cadastrada para este cinema.")
            return
        linha()
        for s in sessoes:
            print(f"  [{s['id']}] {s['filme_titulo']} | Sala {s['sala_numero']}")
            print(f"       {s['data_hora']} | R$ {s['preco']:.2f} | "
                  f"Cap.: {s['capacidade']}")
        linha()

class PublicoView:
    def __init__(self):
        self.ctrl = RegistroPublicoController()
        self.cinema_ctrl = CinemaController()
        self.filme_ctrl = FilmeController()
        self.sessao_ctrl = SessaoController()

    def menu(self):
        while True:
            cabecalho("REGISTRO DE PÚBLICO")
            print("  1. Registrar público de uma sessão")
            print("  2. Total de público por filme")
            print("  3. Total de público por cinema")
            print("  4. Relatório de ocupação por cinema")
            print("  0. Voltar")
            linha()
            op = input("  Opção: ").strip()

            if op == "1":
                self.registrar_publico()
            elif op == "2":
                self.total_por_filme()
            elif op == "3":
                self.total_por_cinema()
            elif op == "4":
                self.relatorio_cinema()
            elif op == "0":
                break
            else:
                erro("Opção inválida.")

    def registrar_publico(self):
        cabecalho("REGISTRAR PÚBLICO")
        res_c = self.cinema_ctrl.listar_cinemas()
        for c in res_c["dados"]:
            print(f"  [{c.id}] {c.nome}")
        linha()
        try:
            cinema_id = int(input("  ID do cinema: "))
        except ValueError:
            erro("ID inválido.")
            return
        res_s = self.sessao_ctrl.listar_sessoes_cinema(cinema_id)
        sessoes = res_s["dados"]
        if not sessoes:
            info("Nenhuma sessão para este cinema.")
            return
        linha()
        for s in sessoes:
            print(f"  [{s['id']}] {s['filme_titulo']} | {s['data_hora']} | "
                  f"Sala {s['sala_numero']}")
        linha()
        dados = {
            "sessao_id": input("  ID da sessão: "),
            "quantidade": input("  Quantidade de espectadores: "),
        }
        res = self.ctrl.registrar_publico(dados)
        if res["sucesso"]:
            sucesso(f"{res['mensagem']} | "
                    f"Público: {res['dados'].quantidade}")
        else:
            erro(res["mensagem"])

    def total_por_filme(self):
        cabecalho("TOTAL DE PÚBLICO POR FILME")
        res_f = self.filme_ctrl.listar_filmes()
        for f in res_f["dados"]:
            print(f"  [{f.id}] {f.titulo}")
        linha()
        try:
            filme_id = int(input("  ID do filme: "))
        except ValueError:
            erro("ID inválido.")
            return
        res = self.ctrl.total_por_filme(filme_id)
        info(f"Total de público: {res['dados']['total']:,} espectadores")

    def total_por_cinema(self):
        cabecalho("TOTAL DE PÚBLICO POR CINEMA")
        res_c = self.cinema_ctrl.listar_cinemas()
        for c in res_c["dados"]:
            print(f"  [{c.id}] {c.nome} – {c.cidade}/{c.estado}")
        linha()
        try:
            cinema_id = int(input("  ID do cinema: "))
        except ValueError:
            erro("ID inválido.")
            return
        res = self.ctrl.total_por_cinema(cinema_id)
        info(f"Total de público: {res['dados']['total']:,} espectadores")

    def relatorio_cinema(self):
        cabecalho("RELATÓRIO DE OCUPAÇÃO")
        res_c = self.cinema_ctrl.listar_cinemas()
        for c in res_c["dados"]:
            print(f"  [{c.id}] {c.nome}")
        linha()
        try:
            cinema_id = int(input("  ID do cinema: "))
        except ValueError:
            erro("ID inválido.")
            return
        res = self.ctrl.relatorio_cinema(cinema_id)
        dados = res["dados"]
        if not dados:
            info("Nenhum registro de público para este cinema.")
            return
        linha()
        print(f"  {'Filme':<25} {'Data/Hora':<17} {'Sala':<5} "
              f"{'Público':<9} {'Ocup.%'}")
        linha()
        for r in dados:
            print(f"  {r['titulo'][:25]:<25} {r['data_hora']:<17} "
                  f"{r['sala']:<5} {r['quantidade']:<9} {r['ocupacao_pct']}%")
        linha()