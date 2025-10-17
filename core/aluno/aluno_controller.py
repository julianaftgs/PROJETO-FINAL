from flask import Blueprint, request, jsonify  #modo dentro do flask para referenciar o arquivo principal
from core.aluno.aluno_service import AlunoService
from core.aluno.aluno import Aluno

#construir objeto
aluno_service = AlunoService()

#Blueprint é a classe
aluno_controller = Blueprint('aluno', __name__, url_prefix='/alunos')

#criar os decorators
@aluno_controller.route('/', methods=['GET'])
def listar_alunos():
    alunos = aluno_service.listar_alunos()
    return jsonify(alunos)

#criar outro endpoint
@aluno_controller.route('/', methods=['POST'])
def adicionar_aluno():
    dados = request.get_json()
    obj_aluno = Aluno(id=0, nome=dados["nome"], idade=dados["idade"], cpf=dados["cpf"])
    aluno = aluno_service.adicionar_aluno(obj_aluno)
    return jsonify(aluno), 201

@aluno_controller.route('/<int:id>', methods=['GET'])
def obter_aluno(id):
    aluno = aluno_service.obter_aluno_por_id(id)
    if aluno:
        return jsonify(aluno)
    else:
        return jsonify({"erro": "Aluno não encontrado"}), 404
    
@aluno_controller.route('/<int:id>', methods=['DELETE'])
def remover_aluno(id):
    sucesso = aluno_service.obter_aluno_por_id(id)
    return jsonify(sucesso)

@aluno_controller.route('/', methods=['PUT'])
def atualizar_aluno():
    dados = request.get_json()
    obj_aluno = Aluno(id=dados["id"], nome=dados["nome"], idade=dados["idade"], cpf=dados["cpf"])
    aluno = aluno_service.atualizar_aluno(obj_aluno)
    if aluno:
        return jsonify(aluno)
    else: 
        return jsonify({"erro": "Aluno não encontrado"}), 404

    