# Requisitos Funcionais e Regras de Negócio

## Requisitos Funcionais

| ID  | Requisito |
|-----|-----------|
| RF01 | Cadastrar cinema com nome, cidade, estado, endereço e capacidade |
| RF02 | Cadastrar salas vinculadas a um cinema |
| RF03 | Cadastrar filmes com título, duração, classificação e sinopse |
| RF04 | Cadastrar gêneros, diretores e atores e associá-los a filmes |
| RF05 | Cadastrar sessões de um filme em uma sala com data/hora e preço |
| RF06 | Registrar o público de uma sessão |
| RF07 | Consultar filmes em cartaz por cinema |
| RF08 | Totalizar público por sessão, por filme e por cinema |
| RF09 | Consultar elenco, diretores e gêneros de um filme |
| RF10 | Gerar relatório de ocupação por cinema |

## Regras de Negócio

| ID  | Regra |
|-----|-------|
| RN01 | Uma sessão deve respeitar um intervalo mínimo de 30 minutos após outra sessão na mesma sala |
| RN02 | A quantidade de público não pode exceder a capacidade da sala |
| RN03 | Só é permitido um registro de público por sessão |
| RN04 | A classificação do filme deve ser: L, 10, 12, 14, 16 ou 18 |
| RN05 | Não pode haver duas salas com o mesmo número em um mesmo cinema |
| RN06 | Capacidade de sala e de cinema devem ser maiores que zero |
| RN07 | Data e hora da sessão devem seguir o formato YYYY-MM-DD HH:MM |
| RN08 | Preço da sessão não pode ser negativo |