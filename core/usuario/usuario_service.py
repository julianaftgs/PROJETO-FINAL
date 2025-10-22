from core.usuario.usuario_repository import UsuarioRepository
from core.usuario.usuario import Usuario  #todos necessitam conhecer o modelo, o controller, o repository e o service.

class UsuarioService: #é uma classe
    def __init__(self):
        self.repository = UsuarioRepository() #propriedade

    def listar_usuarios(self): #traz todos os usuarios
        return self.repository.listar()
    
    def adicionar_usuario(self, usuario):
        if isinstance(usuario, Usuario):  #verificar se este objeto é igual a classe
            return self.repository.adicionar(usuario) #se ele não conseguir criar vai retornar com uma lista vazia, a camada de serviço necessário checar
        else:
            return None
        
    def atualizar_usuario(self, usuario):  
        if isinstance(usuario, Usuario):
            if usuario.id > 0:
                return self.repository.atualizar(usuario)
            else:
                return "ID do aluno é obrigatório para a atualização"
        else:
            return None    

    def remover_usuario(self, usuario_id):
        sucesso = self.repository.remover(usuario_id)
        if not sucesso:
            return None
        else:
           return {"id": usuario_id, "removido": True}    
        
    def obter_usuario_por_id(self, usuario_id):
        usuario = self.repository.obter_por_id(usuario_id)
        if not usuario:
            return None
        else:
            return usuario