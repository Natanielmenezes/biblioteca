# Biblioteca

Sistema de biblioteca em Django (Lab. Programação Back End – P2).

## Estrutura

- `backend/config` – configurações do projeto (settings, urls)
- `backend/leitores` – app de leitores
- `backend/livros` – app de livros
- `backend/emprestimos` – app de empréstimos

## Como rodar

### Com Docker

```bash
cp .env.example .env
docker compose up --build
```

### Sem Docker

```bash
cd backend
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Acesse http://localhost:8000
