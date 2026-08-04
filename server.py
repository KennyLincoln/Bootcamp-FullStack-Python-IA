from flask import Flask, render_template, redirect, request, session

app = Flask(__name__)
app.secret_key = '123123234831983182'

@app.route('/')
def inicio():
    if 'visitas' in session:
        session['visitas'] += 1
    else:
        session['visitas'] = 0

    if 'reinicios' not in session:
        session['reinicios'] = 0

    return render_template('visitas.html', visitas=session['visitas'], reinicios=session['reinicios'])

@app.route('/destruir_sesion')
def destruir_sesion():
    session.clear()
    return redirect('/')


@app.route('/aumentar_dos', methods=['POST'])
def aumentar_dos():
    if 'visitas' in session:
        session['visitas'] += 1
    return redirect('/')


@app.route('/reiniciar', methods=['POST'])
def reiniciar():
    session.pop('visitas')

    if 'reinicios' in session:
        session['reinicios'] += 1
    else:
        session['reinicios'] = 1
        
    return redirect('/')

@app.route('/incrementar', methods=['POST'])
def incrementar():
    cantidad = request.form.get('cantidad', type=int)
    
    if cantidad and 'visitas' in session:
        session['visitas'] += (cantidad - 1)
        
    return redirect('/')


if __name__ == "__main__":
    app.run(debug=True)