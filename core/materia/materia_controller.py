from flask import Blueprint, request, jsonify  #modo dentro do flask para referenciar o arquivo principal
from core.materia.materia_service import MateriaService
from core.materia.materia import Materia
from core.autenticacao.autenticacao import autenticacao

#construir objeto
materia_service = MateriaService()

#Blueprint é a classe
materia_controller = Blueprint('materia', __name__, url_prefix='/materias')

#criar os decorators
@materia_controller.route('/', methods=['GET'])
@autenticacao  # se retornar TRUE aqui irá continuar a operação
def listar_materias():
    materias = materia_service.listar_materias()
    return jsonify(materias)

#criar outro endpoint
@materia_controller.route('/', methods=['POST'])
@autenticacao
def adicionar_materia():
    dados = request.get_json()
    obj_materia = Materia(id=0, nome=dados["nome"], idade=dados["idade"], cpf=dados["cpf"])
    materia = materia_service.adicionar_materia(obj_materia)
    return jsonify(materia), 201

@materia_controller.route('/<int:id>', methods=['GET'])
@autenticacao
def obter_materia(id):
    materia = materia_service.obter_materia_por_id(id)
    if materia:
        return jsonify(materia)
    else:
        return jsonify({"erro": "Materia não encontrado"}), 404
    
@materia_controller.route('/<int:id>', methods=['DELETE'])
@autenticacao
def remover_materia(id):
    sucesso = materia_service.obter_materia_por_id(id)
    return jsonify(sucesso)

@materia_controller.route('/', methods=['PUT'])
@autenticacao
def atualizar_materia():
    dados = request.get_json()
    obj_materia = Materia(id=dados["id"], nome=dados["nome"], idade=dados["idade"], cpf=dados["cpf"])
    materia = materia_service.atualizar_materia(obj_materia)
    if materia:
        return jsonify(materia)
    else: 
        return jsonify({"erro": "Materia não encontrado"}), 404

    