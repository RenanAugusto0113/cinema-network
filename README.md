# 🎬 Sistema de Gestão de Rede de Cinemas

Sistema de informação para centralizar e organizar dados de uma rede
de cinemas com múltiplas unidades, filmes em cartaz, sessões e controle
de público.

## 🏗️ Arquitetura

MVC + Service + Repository com persistência em SQLite.

View -> Controller -> Service -> Repository -> SQLite

## 📁 Estrutura do Projeto

src/
├── model/       # Entidades do domínio
├── view/        # Interface com o usuário
├── controller/  # Camada de controle
├── service/     # Regras de negócio
└── repository/  # Acesso ao banco de dados
docs/
├── diagramas/   # Diagramas UML
└── requisitos/  # Levantamento de requisitos

## ▶️ Como executar

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt

python src/main.py
```

## 👤 Feito por...

- Renan Augusto Cristi Avelar RA: 24000603

Ciência da Computação | UNIFEOB 2026