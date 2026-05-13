# app.py
# ─────────────────────────────────────────────────────────────────────────────
# Flask CRUD Application — Compatible with Flask 2.3+ and Python 3.13
# ─────────────────────────────────────────────────────────────────────────────

from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

# Create Flask app
app = Flask(__name__)

# Database file path — same folder as app.py
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database.db')


# ── HELPER: Get a database connection ─────────────────────────────────────────
def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# ── SETUP: Create table if it does not exist ──────────────────────────────────
def init_db():
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            name    TEXT    NOT NULL,
            age     INTEGER NOT NULL,
            course  TEXT    NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
    print("Database ready.")


# ── READ: Show all students ────────────────────────────────────────────────────
@app.route('/')
def index():
    conn = get_db()
    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()
    return render_template('index.html', students=students)


# ── CREATE: Add a new student ──────────────────────────────────────────────────
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name   = request.form['name']
        age    = request.form['age']
        course = request.form['course']
        conn = get_db()
        conn.execute(
            'INSERT INTO students (name, age, course) VALUES (?, ?, ?)',
            (name, age, course)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')


# ── UPDATE: Edit an existing student ──────────────────────────────────────────
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = get_db()
    if request.method == 'POST':
        name   = request.form['name']
        age    = request.form['age']
        course = request.form['course']
        conn.execute(
            'UPDATE students SET name=?, age=?, course=? WHERE id=?',
            (name, age, course, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    student = conn.execute('SELECT * FROM students WHERE id=?', (id,)).fetchone()
    conn.close()
    return render_template('edit.html', student=student)


# ── DELETE: Remove a student ───────────────────────────────────────────────────
@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute('DELETE FROM students WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))


# ── START ──────────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print("Starting Flask CRUD app...")
    init_db()
    app.run(debug=True, host='127.0.0.1', port=5000)