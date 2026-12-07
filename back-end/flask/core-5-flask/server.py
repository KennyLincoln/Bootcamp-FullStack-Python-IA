import random
from flask import Flask, render_template

app = Flask(__name__)

CARTAS = [
    "1  El Gallo", "2  El Diablito", "3  La Dama", "4  El catrín",
    "5  El paraguas", "6  La sirena", "7  La escalera", "8  La botella",
    "9  El barril", "10 El árbol", "11 El melón", "12 El valiente",
    "13 El gorrito", "14 La muerte", "15 La pera", "16 La bandera",
    "17 El bandolón", "18 El violoncello", "19 La garza", "20 El pájaro",
    "21 La mano", "22 La bota", "23 La luna", "24 El cotorro",
    "25 El borracho", "26 El negrito", "27 El corazón", "28 La sandía",
    "29 El tambor", "30 El camarón", "31 Las jaras", "32 El músico",
    "33 La araña", "34 El soldado", "35 La estrella", "36 El cazo",
    "37 El mundo", "38 El apache", "39 El nopal", "40 El alacrán",
    "41 La rosa", "42 La calavera", "43 La campana", "44 El cantarito",
    "45 El venado", "46 El sol", "47 La corona", "48 La chalupa",
    "49 El pino", "50 El pescado", "51 La palma", "52 La maceta",
    "53 El arpa", "54 La rana"
]

COLORES = ["rosa", "azul", "amarillo"]

def generar_tablero(filas, columnas):
    total_casillas = filas * columnas
    cartas_elegidas = random.sample(CARTAS, min(total_casillas, len(CARTAS)))
    
    tablero = []
    i = 0
    for fila in range(filas):
        nueva_fila = []
        for col in range(columnas):
            if i < len(cartas_elegidas):
                # Asignamos la carta y rotamos el color con i % 3
                casilla = {
                    "texto": cartas_elegidas[i],
                    "color": COLORES[i % 3]
                }
                nueva_fila.append(casilla)
                i += 1
        tablero.append(nueva_fila)
        
    return tablero

@app.route('/loteria')
def nivel_1():
    return render_template('loteria.html', tablero=generar_tablero(4, 4))

@app.route('/loteria/<int:x>')
def nivel_2(x):
    return render_template('loteria.html', tablero=generar_tablero(x, 4))

@app.route('/loteria/<int:x>/<int:y>')
def nivel_3(x, y):
    return render_template('loteria.html', tablero=generar_tablero(x, y))

if __name__ == "__main__":
    app.run(debug=True)