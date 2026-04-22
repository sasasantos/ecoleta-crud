from flask import Flask, jsonify #importar Flask e jsonify
from itens.routes_itens import itens_bp #importar o blueprint de itens
from database import testar_conexao #importar a função de testar conexão com o banco de dados

app = Flask(__name__) #criar a aplicação Flask

app.register_blueprint(itens_bp) #registrar o blueprint de itens

@app.route('/') #definir a rota raiz
def home():
    return jsonify({'message': 'Bem-vindo à API de Itens!'}) #retornar uma mensagem de boas-vindas

@app.route('/testar-bd') #definir a rota para testar a conexão com o banco de dados
def testar_bd():
    if testar_conexao():
        return jsonify({"status": "ok", "msg": "Banco conectado"})
    else:
        return jsonify({"status": "error", "msg": "Erro ao conectar ao banco de dados"}),500
    
#inciar o servidor
if __name__ == '__main__':
    app.run(debug=True)