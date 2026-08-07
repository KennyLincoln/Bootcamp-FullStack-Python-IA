from flask_app.config.mysqlconnection import connectToMySQL
from flask_app.models import estudiante

class Curso:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']
        self.estudiantes = []

    @classmethod
    def save(cls, datos):
        query = "INSERT INTO cursos (nombre, created_at, updated_at) VALUES (%(nombre)s, NOW(), NOW());"
        return connectToMySQL('esquema_estudiantes_cursos').query_db(query, datos)

    @classmethod
    def get_all(cls):
        query = "SELECT * FROM cursos;"
        resultados = connectToMySQL('esquema_estudiantes_cursos').query_db(query)
        cursos = []
        if resultados:
            for fila in resultados:
                cursos.append(cls(fila))
        return cursos

    @classmethod
    def get_curso_con_estudiantes(cls, datos):
        query = "SELECT * FROM cursos LEFT JOIN estudiantes ON estudiantes.curso_id = cursos.id WHERE cursos.id = %(id)s;"
        resultados = connectToMySQL('esquema_estudiantes_cursos').query_db(query, datos)

        if not resultados:
            return None

        curso = cls(resultados[0])

        for fila in resultados:
            if fila['estudiantes.id'] is not None:
                datos_estudiante = {
                    "id": fila['estudiantes.id'],
                    "nombre": fila['estudiantes.nombre'],
                    "apellido": fila['apellido'],
                    "edad": fila['edad'],
                    "created_at": fila['estudiantes.created_at'],
                    "updated_at": fila['estudiantes.updated_at'],
                    "curso_id": fila['curso_id']
                }
                curso.estudiantes.append(estudiante.Estudiante(datos_estudiante))

        return curso