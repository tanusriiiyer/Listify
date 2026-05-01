from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/', methods=['GET', 'POST'])
def home():
    conn = get_db_connection()

    if request.method == 'POST':
        task = request.form.get('task')
        if task:
            conn.execute('INSERT INTO tasks (content) VALUES (?)', (task,))
            conn.commit()
        return redirect('/')

    filter_type = request.args.get('filter')

    if filter_type == 'completed':
        tasks = conn.execute('SELECT * FROM tasks WHERE completed = 1').fetchall()
    elif filter_type == 'pending':
        tasks = conn.execute('SELECT * FROM tasks WHERE completed = 0').fetchall()
    else:
        tasks = conn.execute('SELECT * FROM tasks').fetchall()

    conn.close()
    return render_template('index.html', tasks=tasks)


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = sqlite3.connect('database.db')
    if request.method == 'POST':
        updated_task = request.form.get('task')
        conn.execute('UPDATE tasks SET content = ? WHERE id = ?', (updated_task, id,))
        conn.commit()
        conn.close()
        return redirect('/')
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('edit.html', task = task)

@app.route('/complete/<int:id>')
def complete(id):
    conn = get_db_connection()
    conn.execute('UPDATE tasks SET completed = 1 WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM tasks WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug = True)
