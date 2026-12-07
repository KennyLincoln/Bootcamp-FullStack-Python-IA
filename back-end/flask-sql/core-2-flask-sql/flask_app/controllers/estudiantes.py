from flask_app import app
from flask import render_template, redirect, request
from flask_app.models.curso import Curso
from flask_app.models.estudiante import Estudiante

@app.route('/estudiante')
def nuevo_estudiante():
    todos_cursos = Curso.get_all()
    return render_template("crear_estudiante.html", todos_cursos=todos_cursos)

@app.route('/estudiante/crear', methods=['POST'])
def crear_estudiante():
    datos = {
        "nombre": request.form['nombre'],
        "apellido": request.form['apellido'],
        "edad": request.form['edad'],
        "curso_id": request.form['curso_id']
    }
    Estudiante.save(datos)
    return redirect('/cursos')