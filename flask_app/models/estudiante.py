from flask_app.config.mysqlconnection import connectToMySQL

class Estudiante:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.edad = data['edad']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']
        self.curso_id = data.get('curso_id')

    @classmethod
    def save(cls, datos):
        query = "INSERT INTO estudiantes (nombre, apellido, edad, curso_id, created_at, updated_at) VALUES (%(nombre)s, %(apellido)s, %(edad)s, %(curso_id)s, NOW(), NOW());"
        return connectToMySQL('esquema_estudiantes_cursos').query_db(query, datos)