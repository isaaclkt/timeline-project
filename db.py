import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def get_db_connection():

    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            database=DB_CONFIG['database'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        
        if connection.is_connected():
            print("✅ Conexão com MySQL estabelecida com sucesso!")
            return connection
            
    except Error as e:
        print(f"❌ Erro ao conectar ao MySQL: {e}")
        return None

def close_db_connection(connection):

    if connection and connection.is_connected():
        connection.close()
        print("🔒 Conexão com MySQL encerrada.")