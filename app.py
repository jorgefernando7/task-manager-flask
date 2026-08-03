from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# CONEXÃO COM O BANCO

def conectar_banco():
    return sqlite3.connect("tarefas.db")

# CRIAR TABELA

def criar_tabela():

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tarefas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL
    )
    """)

    cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT NOT NULL UNIQUE,
    senha TEXT NOT NULL
)
""")

    conexao.commit()
    conexao.close()

# CRIANDO ADMIN

def criar_admin():

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("""
    INSERT OR IGNORE INTO usuarios (usuario, senha)
    VALUES (?, ?)
    """, ("admin", "1234"))

    conexao.commit()
    conexao.close()

# ADICIONAR TAREFA

def adicionar_tarefa(nome):

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        "INSERT INTO tarefas (nome) VALUES (?)",
        (nome,)
    )

    conexao.commit()
    conexao.close()

# BUSCAR TAREFAS

def buscar_tarefas():

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM tarefas")

    tarefas = cursor.fetchall()

    conexao.close()

    return tarefas


# PÁGINA PRINCIPAL

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        tarefa = request.form.get("tarefa")

        if tarefa:
            adicionar_tarefa(tarefa)

    tarefas = buscar_tarefas()

    return render_template("index.html", tarefas=tarefas)

# DELETAR TAREFA

@app.route("/deletar/<int:id>")
def deletar(id):

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        "DELETE FROM tarefas WHERE id = ?",
        (id,)
    )

    conexao.commit()
    conexao.close()

    return redirect("/")

# CRIAR BANCO AO INICIAR

criar_tabela()

#ROTA DE LOGIN

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        usuario = request.form["usuario"]
        senha = request.form["senha"]

        conexao = conectar_banco()
        cursor = conexao.cursor()

        cursor.execute("""
        SELECT * FROM usuarios
        WHERE usuario = ?
        AND senha = ?
        """, (usuario, senha))

        usuario_encontrado = cursor.fetchone()

        conexao.close()

        if usuario_encontrado:
            return redirect("/")

        return render_template(
            "login.html",
            erro="Usuário ou senha incorretos."
        )

    return render_template("login.html")

# INICIAR SERVIDOR

criar_tabela()
criar_admin()

if __name__ == "__main__":
    app.run(debug=True)