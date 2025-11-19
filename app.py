from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('alunos.db')
    conn.row_factory = sqlite3.Row
    return conn

# Criar tabela
conn = get_db()
conn.execute('''
CREATE TABLE IF NOT EXISTS alunos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    matricula TEXT NOT NULL,
    curso TEXT NOT NULL,
    email TEXT NOT NULL,
    nota REAL NOT NULL,
    faltas INTEGER NOT NULL
)
''')
conn.commit()
conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/cadastro', methods=['POST'])
def cadastro():
    nome = request.form['nome']
    matricula = request.form['matricula']
    curso = request.form['curso']
    email = request.form['email']
    nota = request.form['nota']
    faltas = request.form['faltas']

    conn = get_db()
    conn.execute(
        'INSERT INTO alunos (nome, matricula, curso, email, nota, faltas) VALUES (?, ?, ?, ?, ?, ?)',
        (nome, matricula, curso, email, nota, faltas)
    )
    conn.commit()
    conn.close()

    return redirect('/listar')

@app.route('/listar')
def listar():
    conn = get_db()
    alunos = conn.execute('SELECT * FROM alunos').fetchall()
    conn.close()
    return render_template('listar.html', alunos=alunos)

# ------------------------
#   EDITAR

@app.route('/editar/<int:id>')
def editar(id):
    conn = get_db()
    aluno = conn.execute('SELECT * FROM alunos WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('editar.html', aluno=aluno)

@app.route('/atualizar/<int:id>', methods=['POST'])
def atualizar(id):
    nome = request.form['nome']
    matricula = request.form['matricula']
    curso = request.form['curso']
    email = request.form['email']
    nota = request.form['nota']
    faltas = request.form['faltas']

    conn = get_db()
    conn.execute('''
        UPDATE alunos SET nome=?, matricula=?, curso=?, email=?, nota=?, faltas=? 
        WHERE id=?
    ''', (nome, matricula, curso, email, nota, faltas, id))
    conn.commit()
    conn.close()

    return redirect('/listar')

# ------------------------
#   EXCLUIR

@app.route('/excluir/<int:id>')
def excluir(id):
    conn = get_db()
    conn.execute('DELETE FROM alunos WHERE id = ?', (id,))
    conn.commit()
    conn.close()

    return redirect('/listar')

if __name__ == '__main__':
    app.run(debug=True)
