import sqlite3
from core.professor.professor import Professor

DB_NAME = "escola.db"

class ProfessorRepository:
    def __init__(self, db_name=DB_NAME):
        self.db_name = db_name

    def conectar(self):
        return sqlite3.connect(self.db_name)

    def listar(self):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, professor, senha, ativo FROM professores;")
        rows = cursor.fetchall()
        conn.close()
        return [
            {"id": row[0], "professor": row[1], "senha": row[2], "ativo": bool(row[3])}
            for row in rows
        ]

    def obter_por_id(self, professor_id):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, professor, senha, ativo FROM professores WHERE id = ?;", (professor_id,))
        row = cursor.fetchone()
        conn.close()
        if row:
            return {"id": row[0], "professor": row[1], "senha": row[2], "ativo": bool(row[3])}
        return None

    def adicionar(self, obj_professor: Professor):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO professores (professor, senha, ativo) VALUES (?, ?, ?);",
            (obj_professor.professor, obj_professor.senha, int(obj_professor.ativo)),
        )
        conn.commit()
        novo_id = cursor.lastrowid
        conn.close()
        return {"id": novo_id, "professor": obj_professor.professor, "ativo": obj_professor.ativo}

    def atualizar(self, obj_professor: Professor):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE usuarios SET usuario = ?, senha = ?, ativo = ? WHERE id = ?;",
           (obj_professor.professor, obj_professor.senha, int(obj_professor.ativo), obj_professor.id),
        )
        conn.commit()
        linhas = cursor.rowcount
        conn.close()
        return linhas > 0

    def remover(self, professor_id):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM professores WHERE id = ?;", (professor_id,))
        conn.commit()
        linhas = cursor.rowcount
        conn.close()
        return linhas > 0
   
    def buscar_professor_por_professor_senha(self, professor, senha):
        conn = self.conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, professor, senha, ativo FROM professores WHERE usuario = ? AND senha = ? AND ativo = 1;", (professor, senha))
        row = cursor.fetchone()
        conn.close()
        if row:
            return {"id": row[0], "professor": row[1], "senha": row[2], "ativo": bool(row[3])}
        return None