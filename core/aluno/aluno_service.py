from core.aluno.aluno_repository import AlunoRepository
from core.aluno.aluno import Aluno  #todos necessitam conhecer o modelo, o controller, o repository e o service.

class AlunoService: #é uma classe
    def __init__(self):
        self.repository = AlunoRepository #propriedade

    def listar_alunos(self):
        return self.repository.listar()
    
    def adicionar_aluno(self, aluno):
        if isinstance(aluno, Aluno):  #verificar se este objeto é igual a classe
            return self.repository.adicionar(aluno) #se ele não conseguir criar vai retornar com uma lista vazia, a camada de serviço necessário checar
        else:
            return None