# Biblioteca API

API REST de uma biblioteca (leitores, livros e empréstimos) feita com Django, Django REST Framework, PostgreSQL e Docker.

## Aluno

- **Nome:** Nataniel Martins Menezes
- **Matrícula:** 202421003

## Links

- **GitHub:** https://github.com/Natanielmenezes/biblioteca
- **Docker Hub:** https://hub.docker.com/r/natanieliris/biblioteca-web

## Como rodar o projeto

1. Clone o repositório: `git clone https://github.com/Natanielmenezes/biblioteca.git`
2. Entre na pasta: `cd biblioteca`
3. Crie o arquivo `.env` a partir do exemplo: `cp .env.example .env`
4. Suba o projeto: `docker compose up --build`
5. Acesse a API em: http://localhost:8000/api/

## Rotas principais

- http://localhost:8000/api/livros/
- http://localhost:8000/api/leitores/
- http://localhost:8000/api/emprestimos/
- http://localhost:8000/api/emprestimos/ativos/
- http://localhost:8000/admin/

## Imagem no Docker Hub

`docker pull natanieliris/biblioteca-web:v1`
