
print("--- 1 - Básico ---")
def basico():
    for i in range(101):
        print(i)

basico()

print("--- 2 - Múltiples de 2 ---")
def multiples_de_dos():
    for i in range(2, 501, 2):
        print(i)

multiples_de_dos()

print("--- 3 - Contando Vanilla Ice ---")
def contando_vanilla_ice():
    for i in range(1, 101):
        if i % 10 == 0:
            print("baby")
        elif i % 5 == 0:
            print("ice ice")
        else:
            print(i)

contando_vanilla_ice()

print("--- 4 - Wow. Número gigante a la vista ---")
def numero_gigante():
    suma_total = 0
    for i in range(0, 500001, 2):
        suma_total += i
    print("La suma total es:", suma_total)

numero_gigante()

print("--- 5 - Regrésame al 3 ---")
def regresame_al_tres():
    for i in range(2024, 0, -3):
        print(i)

regresame_al_tres()

print("--- 6 - Contador dinámico ---")
def contador_dinamico(numInicial, numFinal, multiplo):
    for i in range(numInicial, numFinal + 1):
        if i % multiplo == 0:
            print(i)

contador_dinamico(3, 10, 2)