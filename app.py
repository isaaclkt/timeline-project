# app.py
# Aplicação Flask principal

from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_db_connection, close_db_connection
from models.post_model import (
    get_all_posts,
    get_post_by_id,
    create_post,
    update_post,
    delete_post
)

# Inicializa a aplicação Flask
app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui_123'  # Necessário para flash messages

# ========== ROTA PRINCIPAL - TIMELINE ==========
@app.route('/')
def index():
    """
    Exibe a timeline com todos os posts (do mais recente ao mais antigo).
    """
    posts = get_all_posts()
    return render_template('timeline.html', posts=posts)

# ========== CRIAR POST ==========
@app.route('/create', methods=['GET', 'POST'])
def create():
    """
    GET: Exibe formulário de criação
    POST: Processa criação do post
    """
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        
        if title and content:
            if create_post(title, content):
                return redirect(url_for('index'))
            else:
                return "❌ Erro ao criar post", 500
        else:
            return "❌ Título e conteúdo são obrigatórios", 400
    
    return render_template('create.html')

# ========== EDITAR POST ==========
@app.route('/edit/<int:post_id>', methods=['GET', 'POST'])
def edit(post_id):
    """
    GET: Exibe formulário de edição com dados do post
    POST: Processa atualização do post
    """
    post = get_post_by_id(post_id)
    
    if not post:
        return "❌ Post não encontrado", 404
    
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        
        if title and content:
            if update_post(post_id, title, content):
                return redirect(url_for('index'))
            else:
                return "❌ Erro ao atualizar post", 500
        else:
            return "❌ Título e conteúdo são obrigatórios", 400
    
    return render_template('edit.html', post=post)

# ========== DELETAR POST ==========
@app.route('/delete/<int:post_id>')
def delete(post_id):
    """
    Deleta um post e redireciona para a timeline.
    """
    if delete_post(post_id):
        return redirect(url_for('index'))
    else:
        return "❌ Erro ao deletar post", 500

# ========== TESTE DE CONEXÃO (mantemos para debug) ==========
@app.route('/test-db')
def test_db():
    """
    Rota para testar a conexão com o banco de dados.
    """
    connection = get_db_connection()
    
    if connection:
        close_db_connection(connection)
        return "<h2>✅ Conexão com MySQL funcionando!</h2>"
    else:
        return "<h2>❌ Erro na conexão com MySQL.</h2>"

# Executa a aplicação
if __name__ == '__main__':
    app.run(debug=True)
