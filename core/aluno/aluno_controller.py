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
    obj_aluno = Aluno(id=0, nome=dados["nome"])
    aluno_service.adicionar_aluno(obj_aluno)
