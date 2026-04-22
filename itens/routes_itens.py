from flask import Blueprint, request, jsonify
from itens.model_itens import *

itens_bp = Blueprint('itens', __name__)

#Endpoint GET- listar todos os itens
@itens_bp.route('/itens', methods=['GET'])
def get_itens():
    return jsonify(listar_itens())

#Endpoint GET- buscar item por ID
@itens_bp.route('/itens/<int:id>', methods=['GET'])
def get_item(id):
    item = buscar_item(id)
    if item:
        return jsonify(item)
    else:
        return jsonify({'message': 'Item não encontrado'}), 404
    
#Endpoint POST- criar um novo item
@itens_bp.route('/itens', methods=['POST'])
def create_item():
    dados = request.json

    # agora usando o nome do item
    id= criar_item (dados['nome_do_item'])

    return jsonify({
        "msg": "Item criado com sucesso",
        "id": id
    }), 201

#Endpoint PUT- atualizar um item existente
@itens_bp.route('/itens/<int:id>', methods=['PUT'])
def put_item(id):
    dados = request.json

    atualizar_item(id, dados['nome_do_item'])

    return jsonify({'message': 'Item atualizado com sucesso'})

#Endpoint DELETE- excluir um item
@itens_bp.route('/itens/<int:id>', methods=['DELETE'])
def delete_item(id):
    delete_item(id)

    return jsonify({'message': 'Item excluído com sucesso'})
