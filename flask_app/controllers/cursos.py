from flask_app import app
from flask import render_template, redirect, request
from flask_app.models.curso import Curso

@app.route('/')
@app.route('/cursos')
def cursos():
    todos_cursos = Curso.get_all()
    return render_template("cursos.html", todos_cursos=todos_cursos)

@app.route('/curso/crear', methods=['POST'])
def crear_curso():
    datos = {
        "nombre": request.form['nombre']
    }
    Curso.save(datos)
    return redirect('/cursos')

@app.route('/cursos/<int:id>')
def mostrar_curso(id):
    datos = {"id": id}
    curso = Curso.get_curso_con_estudiantes(datos)
    return render_template("detalle_curso.html", curso=curso)