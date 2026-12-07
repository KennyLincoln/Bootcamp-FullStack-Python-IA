import random
from flask import Flask, render_template, redirect, request, session

app = Flask(__name__)
app.secret_key = '123123234831983182' 

@app.route('/')
def inicio():
    return render_template('formulario.html')

@app.route('/enviar', methods=['POST'])
def enviar():
    session['nombre'] = request.form['nombre']
    session['lugar'] = request.form['lugar']
    session['numero'] = request.form['numero']
    session['comida'] = request.form['comida']
    # bonus
    session['profesion'] = request.form['profesion']  
    session['tipo_destino'] = random.choice(['bueno', 'malo'])

    return redirect('/futuro')

@app.route('/futuro')
def futuro():
    if 'nombre' not in session:
        return redirect('/')

    return render_template('futuro.html')

@app.route('/reiniciar')
def reiniciar():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)