import re
from flask import flash
from flask_app.config.mysqlconnection import connectToMySQL

EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
PASSWORD_REGEX = re.compile(r'^(?=.*[A-Z])(?=.*\d).+$')

class Usuario:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.password = data['password']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    @classmethod
    def guardar(cls, datos):
        query = """
            INSERT INTO usuarios (nombre, apellido, email, password, created_at, updated_at)
            VALUES (%(nombre)s, %(apellido)s, %(email)s, %(password)s, NOW(), NOW());
        """
        return connectToMySQL('esquema_usuarios').query_db(query, datos)

    @classmethod
    def buscar_por_email(cls, datos):
        query = "SELECT * FROM usuarios WHERE email = %(email)s;"
        resultados = connectToMySQL('esquema_usuarios').query_db(query, datos)
        if len(resultados) == 1:
            return cls(resultados[0])
        return False

    @classmethod
    def get_one(cls, datos):
        query = "SELECT * FROM usuarios WHERE id = %(id)s;"
        resultado = connectToMySQL('esquema_usuarios').query_db(query, datos)
        if resultado:
            return cls(resultado[0])
        return None

    @staticmethod
    def validar_registro(usuario):
        es_valido = True

        # Nombre: solo letras, al menos 2 caracteres y que no esté vacía
        if not usuario['nombre'].isalpha() or len(usuario['nombre'].strip()) < 2:
            flash("El nombre debe tener al menos 2 caracteres y contener solo letras.", "registro")
            es_valido = False

        # Apellido: solo letras, al menos 2 caracteres y que no esté vacía
        if not usuario['apellido'].isalpha() or len(usuario['apellido'].strip()) < 2:
            flash("El apellido debe tener al menos 2 caracteres y contener solo letras.", "registro")
            es_valido = False

        # E-mail: formato correcto de correo, que no exista previamente en la base de datos y que no esté vacía
        if not EMAIL_REGEX.match(usuario['email']):
            flash("El correo electrónico no tiene un formato válido.", "registro")
            es_valido = False
        elif Usuario.buscar_por_email({'email': usuario['email']}):
            flash("El correo electrónico ya está registrado.", "registro")
            es_valido = False

        # Contraseña: al menos 8 caracteres y que no esté vacía
        if len(usuario['password']) < 8:
            flash("La contraseña debe tener al menos 8 caracteres.", "registro")
            es_valido = False

        # Contraseña: Validar al menos una mayúscula y un número
        elif not PASSWORD_REGEX.match(usuario['password']):
            flash("La contraseña debe incluir al menos una letra mayúscula y un número.", "registro")
            es_valido = False

        #Confirmación de contraseña: que coincida con la contraseña
        if usuario['password'] != usuario['confirm_password']:
            flash("Las contraseñas no coinciden.", "registro")
            es_valido = False

        return es_valido