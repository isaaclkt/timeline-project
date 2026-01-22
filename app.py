from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_db_connection, close_db_connection
from models.post_model import (
    get_all_posts,
    get_post_by_id,
    create_post,
    update_post,
    delete_post
)


app = Flask(__name__)
app.secret_key = 'sua_chave_secreta_aqui_123' 


@app.route('/')
def index():
    search_query = request.args.get('search', '').strip()
    
    if search_query:

        posts = search_posts(search_query)
    else:

        posts = get_all_posts()
    
    return render_template('timeline.html', posts=posts, search_query=search_query)


def search_posts(query):

    connection = get_db_connection()
    if not connection:
        return []
    
    cursor = connection.cursor(dictionary=True)
    
    search_pattern = f"%{query}%"
    cursor.execute(
        """
        SELECT * FROM posts 
        WHERE title LIKE %s OR content LIKE %s 
        ORDER BY created_at DESC
        """,
        (search_pattern, search_pattern)
    )
    
    posts = cursor.fetchall()
    cursor.close()
    close_db_connection(connection)
    
    return posts

@app.route('/create', methods=['GET', 'POST'])
def create():

    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        
        # Validação
        if not title:
            flash('❌ O título é obrigatório!', 'error')
            return render_template('create.html', title=title, content=content)
        
        if not content:
            flash('❌ O conteúdo é obrigatório!', 'error')
            return render_template('create.html', title=title, content=content)
        
        if len(title) > 200:
            flash('❌ O título deve ter no máximo 200 caracteres!', 'error')
            return render_template('create.html', title=title, content=content)
        
        # Criar post
        if create_post(title, content):
            flash('✅ Post criado com sucesso!', 'success')
            return redirect(url_for('index'))
        else:
            flash('❌ Erro ao criar post. Tente novamente.', 'error')
            return render_template('create.html', title=title, content=content)
    
    return render_template('create.html')


@app.route('/edit/<int:post_id>', methods=['GET', 'POST'])
def edit(post_id):

    post = get_post_by_id(post_id)
    
    if not post:
        flash('❌ Post não encontrado!', 'error')
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        content = request.form.get('content', '').strip()
        
        if not title:
            flash('❌ O título é obrigatório!', 'error')
            return render_template('edit.html', post=post)
        
        if not content:
            flash('❌ O conteúdo é obrigatório!', 'error')
            return render_template('edit.html', post=post)
        
        if len(title) > 200:
            flash('❌ O título deve ter no máximo 200 caracteres!', 'error')
            return render_template('edit.html', post=post)

        if update_post(post_id, title, content):
            flash('✅ Post atualizado com sucesso!', 'success')
            return redirect(url_for('index'))
        else:
            flash('❌ Erro ao atualizar post. Tente novamente.', 'error')
            return render_template('edit.html', post=post)
    
    return render_template('edit.html', post=post)

@app.route('/delete/<int:post_id>')
def delete(post_id):

    if delete_post(post_id):
        flash('✅ Post deletado com sucesso!', 'success')
    else:
        flash('❌ Erro ao deletar post. Tente novamente.', 'error')
    
    return redirect(url_for('index'))

@app.route('/test-db')
def test_db():

    connection = get_db_connection()
    
    if connection:
        close_db_connection(connection)
        return "<h2>✅ Conexão com MySQL funcionando!</h2>"
    else:
        return "<h2>❌ Erro na conexão com MySQL.</h2>"

if __name__ == '__main__':
    app.run(debug=True)