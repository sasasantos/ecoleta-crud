from database import conectar #conexão com o banco de dados

#Função para LISTAR TODOS OS ITENS RECICLÁVEIS
def listar_itens():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM itens_reciclaveis")
    dados = cursor.fetchall()

    conn.close()

    return [dict(item) for item in dados]

#Função para BUSCAR ITEM POR ID
def buscar_item(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM itens_reciclaveis WHERE id = ?",
          (id,)
    )

    dado = cursor.fetchone()
    conn.close()

    return dict(dado) if dado else None

#Função para CRIAR NOVO ITEM
def criar_item(nome_do_item):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO itens_reciclaveis (nome_do_item) VALUES (?)",
        (nome_do_item,)
    )

    conn.commit()
    id = cursor.lastrowid

    conn.close()

    return id

#Função para ATUALIZAR ITEM
def atualizar_item(id, nome_do_item):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE itens_reciclaveis SET nome_do_item = ? WHERE id = ?",
        (nome_do_item, id)
    )

    conn.commit()
    conn.close()

#Função para DELETAR ITEM
def deletar_item(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM itens_reciclaveis WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()