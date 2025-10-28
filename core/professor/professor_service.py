from core.professor.professor_repository import ProfessorRepository
from core.professor.professor import Professor  #todos necessitam conhecer o modelo, o controller, o repository e o service.

class ProfessorService: #é uma classe
    def __init__(self):
        self.repository = ProfessorRepository() #propriedade

    def listar_professores(self): #traz todos os professores
        return self.repository.listar()
    
    def adicionar_professor(self, professor):
        if isinstance(professor, Professor):  #verificar se este objeto é igual a classe
            return self.repository.adicionar(professor) #se ele não conseguir criar vai retornar com uma lista vazia, a camada de serviço necessário checar
        else:
            return None
        
    def atualizar_professor(self, professor):  
        if isinstance(professor, Professor):
            if professor.id > 0:
                return self.repository.atualizar(professor)
            else:
                return "ID do professor é obrigatório para a atualização"
        else:
            return None    

    def remover_professor(self, professor_id):
        sucesso = self.repository.remover(professor_id)
        if not sucesso:
            return None
        else:
           return {"id": professor_id, "removido": True}    
        
    def obter_professor_por_id(self, professor_id):
        professor = self.repository.obter_por_id(professor_id)
        if not professor:
            return None
        else:
            return professor