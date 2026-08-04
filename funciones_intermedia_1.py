
matriz = [[10, 15, 20], [3, 7, 14]]

cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

def actualizar_valores():

    matriz[1][0] = 6
    print("Matriz:", matriz)

    cantantes[0]["nombre"] = "Enrique Martin Morales"
    print("Cantantes:", cantantes)

    ciudades["México"][2] = "Monterrey"
    print("Ciudades:", ciudades)

    coordenadas[0]["latitud"] = 9.9355431
    print("Coordenadas actualizadas:", coordenadas)


print("=== 1. Actualizar valores en diccionarios y listas")
actualizar_valores()

def iterarDiccionario(lista):
    for diccionario in lista:
        linea = []
        for llave, valor in diccionario.items():
            linea.append(f"{llave} - {valor}")
        print(", ".join(linea))

print("2 - Iterar a través de una lista de diccionarios")
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]
iterarDiccionario(cantantes)

def iterarDiccionario2(llave, lista):
    for diccionario in lista:
        if llave in diccionario:
            print(diccionario[llave])

print(" 3 - Obtener valores de una lista de diccionarios")
print("Nombres:")
iterarDiccionario2("nombre", cantantes)

print("Paises:")
iterarDiccionario2("pais", cantantes)

def imprimirInformacion(diccionario):
    for clave, lista in diccionario.items():
        print(f"{len(lista)} {clave.upper()}")
        for elemento in lista:
            print(elemento)
            
print("4 - Iterar a través de un diccionario con valores de lista")
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}
imprimirInformacion(costa_rica)