from flask_app import app
from flask import render_template,redirect,request,session,flash
from flask_app.models.usuario import Usuario #Importamos desde models

@app.route('/')
@app.route('/usuarios')
def usuarios():
    todos_usuarios = Usuario.get_all()
    return render_template("usuarios.html", todos_usuarios=todos_usuarios)

@app.route('/usuario/nuevo')
def nuevo_usuario():
    return render_template("crear.html")

@app.route('/crear', methods=['POST'])
def crear():
    datos = {
        "nombre": request.form['nombre'],
        "apellido": request.form['apellido'],
        "email": request.form['email']
    }
    Usuario.save(datos)
    return redirect('/usuarios')

@app.route('/usuario/<int:usuario_id>')
def detalle(usuario_id):
    datos = {'id': usuario_id}
    usuario = Usuario.get_one(datos)
    return render_template("detalle.html", usuario=usuario)

@app.route('/usuario/editar/<int:usuario_id>')
def editar(usuario_id):
    datos = {'id': usuario_id}
    usuario = Usuario.get_one(datos)
    return render_template("editar.html", usuario=usuario)

@app.route('/actualizar/<int:usuario_id>', methods=['POST'])
def actualizar(usuario_id):
    datos = {
        'id': usuario_id,
        "nombre": request.form['nombre'],
        "apellido": request.form['apellido'],
        "email": request.form['email']
    }
    Usuario.update(datos)
    return redirect('/usuarios')

@app.route('/borrar/<int:usuario_id>')
def borrar(usuario_id):
    datos = {'id': usuario_id}
    Usuario.delete(datos)
    return redirect('/usuarios')

if __name__ == "__main__":
    app.run(debug=True)