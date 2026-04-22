#arquivo database.py
import sqlite3 #importar a biblioteca para trabalhar com banco de dados SQLite
import os #importar a biblioteca para lidar com caminhos de arquivos

BASE_DIR = os.path.dirname(os.path.abspath(__file__)) #obter o diretório do arquivo atual

def conectar(): #função responsável pro criar a conexão com o banco
    caminho = os.path.join(BASE_DIR, "bd-ecoleta.db") #definir o caminho do banco de dados
    conn = sqlite3.connect(caminho) #criar a conexão com o banco de dados
    conn.row_factory = sqlite3.Row #configurar a conexão para retornar os resultados como dicionários
    return conn #retornar a conexão criada

def testar_conexao():
    try:
        conectar().close()#abre e fecha a conexão
        print("Conexão com o banco de dados bem-sucedida!")
    except Exception as e:
        print(f"Erro ao conectar ao banco de dados: {e}")