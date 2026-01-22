from db import get_db_connection, close_db_connection

def get_all_posts():
    connection = get_db_connection()
    if not connection:
        return []

    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM posts ORDER BY created_at DESC")
    posts = cursor.fetchall()

    cursor.close()
    close_db_connection(connection)

    return posts

def get_post_by_id(post_id):
    connection = get_db_connection()
    if not connection:
        return None

    cursor = connection.cursor(dictionary=True)
    cursor.execute("SELECT * FROM posts WHERE id = %s", (post_id,))
    post = cursor.fetchone()

    cursor.close()
    close_db_connection(connection)

    return post

def create_post(title, content):
    connection = get_db_connection()
    if not connection:
        return False 

    try:
        cursor = connection.cursor()
        cursor.execute(
            "INSERT INTO posts (title, content) VALUES (%s, %s)",
            (title, content)
        )
        connection.commit()
        cursor.close()
        close_db_connection(connection)
        return True
    except Exception as e:
        print(f"Erro ao criar post: {e}")
        close_db_connection(connection)
        return False

def update_post(post_id, title, content):
    connection = get_db_connection() 
    if not connection:
        return False
    
    try: 
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE posts SET title = %s, content = %s WHERE id = %s",
            (title, content, post_id)
        )
        connection.commit()
        cursor.close()
        close_db_connection(connection)
        return True
    except Exception as e:
        print(f"Erro ao atualizar post: {e}")
        close_db_connection(connection)
        return False

def delete_post(post_id):
    connection = get_db_connection()
    if not connection:
        return False
    
    try:
        cursor = connection.cursor()
        cursor.execute("DELETE FROM posts WHERE id = %s", (post_id,))
        connection.commit()
        cursor.close()
        close_db_connection(connection)
        return True
    except Exception as e:
        print(f"Erro ao deletar post: {e}")
        close_db_connection(connection)
        return False
