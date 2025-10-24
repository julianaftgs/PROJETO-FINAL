from core.materia.materia_repository import MateriaRepository
from core.materia.materia import Materia  #todos necessitam conhecer o modelo, o controller, o repository e o service.

class AlunoService: #é uma classe
    def __init__(self):
        self.repository = MateriaRepository() #propriedade

    def listar_marterias(self): 
        return self.repository.listar()
    
    def adicionar_materia(self, materia):
        if isinstance(materia, Materia):  #verificar se este objeto é igual a classe
            return self.repository.adicionar(aluno) #se ele não conseguir criar vai retornar com uma lista vazia, a camada de serviço necessário checar
        else:
            return None
        
    def atualizar_aluno(self, aluno):  
        if isinstance(aluno, Aluno):
            if aluno.id > 0:
                return self.repository.atualizar(aluno)
            else:
                return "ID do aluno é obrigatório para a atualização"
        else:
            return None    

    def remover_aluno(self, aluno_id):
        sucesso = self.repository.remover(aluno_id)
        if not sucesso:
            return None
        else:
           return {"id": aluno_id, "removido": True}    
        
    def obter_aluno_por_id(self, aluno_id):
        aluno = self.repository.obter_por_id(aluno_id)
        if not aluno:
            return None
        else:
            return aluno
           