from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('todo.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    todos = conn.execute('SELECT todo.id, title, name FROM todo JOIN category ON todo.category_id = category.id').fetchall()
    categories = conn.execute('SELECT * FROM category').fetchall()
    conn.close()
    return render_template('index.html', todos=todos, categories=categories)

@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    category_id = request.form['category']
    conn = get_db_connection()
    conn.execute('INSERT INTO todo (title, category_id) VALUES (?, ?)', (title, category_id))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_db_connection()
    if request.method == 'POST':
        title = request.form['title']
        category_id = request.form['category']
        conn.execute('UPDATE todo SET title = ?, category_id = ? WHERE id = ?', (title, category_id, id))
        conn.commit()
        conn.close()
        return redirect('/')
    else:
        todo = conn.execute('SELECT * FROM todo WHERE id = ?', (id,)).fetchone()
        categories = conn.execute('SELECT * FROM category').fetchall()
        conn.close()
        return render_template('edit.html', todo=todo, categories=categories)

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM todo WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)

