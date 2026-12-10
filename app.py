from flask import Flask, render_template, request, redirect, url_for
from prisma import Prisma
import asyncio

app = Flask(__name__)

async def db_action(action):
    db = Prisma()
    await db.connect()
    try:
        return await action(db)
    finally:
        await db.disconnect()

@app.get('/')
def index():
    todos = asyncio.run(db_action(lambda db: db.todo.find_many(order={'id': 'desc'})))
    return render_template('index.html', todos=todos)

@app.post('/add')
def add_todo():
    title = request.form.get('title', '').strip()
    if title:
        asyncio.run(db_action(lambda db: db.todo.create(data={'title': title})))
    return redirect(url_for('index'))

@app.post('/toggle/<int:todo_id>')
def toggle_todo(todo_id):
    async def toggle(db):
        todo = await db.todo.find_unique(where={'id': todo_id})
        if todo:
            await db.todo.update(where={'id': todo_id}, data={'completed': not todo.completed})
    asyncio.run(db_action(toggle))
    return redirect(url_for('index'))

@app.post('/delete/<int:todo_id>')
def delete_todo(todo_id):
    async def delete(db):
        todo = await db.todo.find_unique(where={'id': todo_id})
        if todo:
            await db.todo.delete(where={'id': todo_id})
    asyncio.run(db_action(delete))
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
