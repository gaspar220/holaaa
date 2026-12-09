import numpy as np


def es_primo(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True


def potencia(base, exponente):
    resultado = 1
    for k in range(exponente):
        resultado = resultado * base
    return resultado


def factores_son_primos(matriz, fila):
    for j in range(len(matriz[fila])):
        if matriz[fila][j] > 0 and not es_primo(j):
            return False
    return True


def producto_factores(matriz, fila):
    producto = 1
    for j in range(len(matriz[fila])):
        if matriz[fila][j] > 0:
            producto = producto * potencia(j, int(matriz[fila][j]))
    return producto


# Lectura del archivo y llenado de la matriz
archivo = open("factorizaciones.txt")
tamano = archivo.readline().strip().split(";")
filas = int(tamano[0])
columnas = int(tamano[1])
matriz = np.zeros((filas, columnas))
numeros = []

i = 0
linea = archivo.readline().strip()
while linea != "":
    partes = linea.split(";")
    numeros.append(int(partes[0]))
    factores = partes[1].split(",")
    for texto in factores:
        factor = int(texto)
        matriz[i][factor] = matriz[i][factor] + 1
    i = i + 1
    linea = archivo.readline().strip()
archivo.close()

print("Matriz creada:", filas, "filas x", columnas, "columnas")
print()

# Validacion de cada descomposicion
correctas = 0
solo_no_primo = 0
solo_producto = 0
ambos = 0
#estas podrian ser dos matrices de 1 col, pa evitar el pre-llenado
conteo_no_primos = []
conteo_primos_correctas = []
for j in range(columnas):
    conteo_no_primos.append(0)
    conteo_primos_correctas.append(0)

print("=== ERRORES ENCONTRADOS ===")
for i in range(len(numeros)):
    primos_ok = factores_son_primos(matriz, i)
    producto = producto_factores(matriz, i)
    producto_ok = producto == numeros[i]

    if primos_ok and producto_ok:
        correctas = correctas + 1
        for j in range(columnas):
            if matriz[i][j] > 0:
                conteo_primos_correctas[j] = conteo_primos_correctas[j] + 1
    elif producto_ok:
        solo_no_primo = solo_no_primo + 1
        print(numeros[i], "-> factor no primo")
    elif primos_ok:
        solo_producto = solo_producto + 1
        print(numeros[i], "-> producto incorrecto (da " + str(producto) + ")")
    else:
        ambos = ambos + 1
        print(numeros[i], "-> factor no primo y producto incorrecto (da " + str(producto) + ")")

    for j in range(columnas):
        if matriz[i][j] > 0 and not es_primo(j):
            conteo_no_primos[j] = conteo_no_primos[j] + int(matriz[i][j])

# Analisis
mayor_no_primo = 0
mayor_primo = 0
for j in range(columnas):
    if conteo_no_primos[j] > conteo_no_primos[mayor_no_primo]:
        mayor_no_primo = j
    if conteo_primos_correctas[j] > conteo_primos_correctas[mayor_primo]:
        mayor_primo = j

print()
print("=== RESUMEN ===")
print("Numeros revisados:", len(numeros))
print("Descomposiciones correctas:", correctas)
print("Descomposiciones con error:", solo_no_primo + solo_producto + ambos)
print("  Solo por factor no primo:", solo_no_primo)
print("  Solo por producto incorrecto:", solo_producto)
print("  Por ambos motivos:", ambos)

if conteo_no_primos[mayor_no_primo] > 0:
    print("Factor no primo mas frecuente:", mayor_no_primo,
          "(aparece " + str(conteo_no_primos[mayor_no_primo]) + " veces)")
else:
    print("Factor no primo mas frecuente: no hay factores no primos")

if conteo_primos_correctas[mayor_primo] > 0:
    print("Primo en mas descomposiciones correctas:", mayor_primo,
          "(en " + str(conteo_primos_correctas[mayor_primo]) + ")")
else:
    print("Primo en mas descomposiciones correctas: no hay descomposiciones correctas")