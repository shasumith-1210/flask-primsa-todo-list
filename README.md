<<<<<<< HEAD
# Flask Prisma Todo

A small server-rendered Todo app using Flask, Jinja2, Prisma Client Python, and SQLite. It does not expose REST API endpoints and does not use React or browser `fetch()`; normal HTML forms submit to Flask routes.

## Requirements
- Python version supported by the installed Prisma Client Python release
- Node.js/npm may be required by Prisma's engine/tooling during client generation

## Windows PowerShell setup

```powershell
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m prisma generate
python -m prisma db push
python app.py
```

Open http://127.0.0.1:5000.

## How it works
- Flask receives regular browser form submissions (`POST /add`, `POST /toggle/<id>`, `POST /delete/<id>`).
- Jinja2 renders the HTML page on the server.
- Prisma Client Python performs database reads and writes.
- SQLite stores the todo records in `prisma/dev.db`.

These routes are server-rendered page actions, not a REST API intended for a separate frontend. Prisma Client Python is a community-maintained Python implementation; check its current compatibility notes if generation or installation fails.
