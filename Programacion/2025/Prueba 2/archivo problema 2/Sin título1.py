# Nombre: Gaspar Antonio Rojas Caceres
import numpy as np


def leer_tablero(lineas, linea_actual, filas, cols):
    tablero = np.zeros((filas, cols), dtype=int)
    naves = 0
    f = 0
    while f < filas:
        fila_str = lineas[linea_actual].strip().split(",")
        c = 0
        while c < cols:
            val = int(fila_str[c].strip())
            tablero[f, c] = val
            if val == 1:
                naves += 1
            c += 1
        linea_actual += 1
        f += 1
    return tablero, naves, linea_actual


def imprimir_matriz(m):
    filas = m.shape[0]
    cols = m.shape[1]
    f = 0
    while f < filas:
        linea = ""
        c = 0
        while c < cols:
            val = m[f, c]
            if val == 1:
                linea += "1"
            elif val == 0:
                linea += "-"
            elif val == -1:
                linea += "X"
            else:
                linea += "0"
            c += 1
        print(linea)
        f += 1
    print()


def obtener_coordenadas(misil, largo, x, y):
    # Matriz de coordenadas afectadas: cada fila es [px, py]
    coords = [[x, y]]
    d = 1
    while d <= largo:
        if misil == "lineal":
            coords.append([x, y - d])
            coords.append([x, y + d])
        elif misil == "cruz":
            coords.append([x - d, y])
            coords.append([x + d, y])
            coords.append([x, y - d])
            coords.append([x, y + d])
        elif misil == "x":
            coords.append([x - d, y - d])
            coords.append([x - d, y + d])
            coords.append([x + d, y - d])
            coords.append([x + d, y + d])
        d += 1
    return np.array(coords, dtype=int)


def aplicar_ataque(tablero_obj, coords):
    filas = tablero_obj.shape[0]
    cols = tablero_obj.shape[1]
    impactos = 0
    fuera_rango = False

    i = 0
    while i < coords.shape[0]:
        px = coords[i, 0]
        py = coords[i, 1]
        if 0 <= px < filas and 0 <= py < cols:
            if tablero_obj[px, py] == 1:
                tablero_obj[px, py] = -1
                impactos += 1
            elif tablero_obj[px, py] == 0:
                tablero_obj[px, py] = -2
        else:
            fuera_rango = True
        i += 1
    return impactos, fuera_rango


# --- PROGRAMA PRINCIPAL ---
archivo = open("batallas.txt", "r", encoding="utf-8")
lineas = archivo.readlines()
archivo.close()

num_batallas = int(lineas[0].strip())
linea_actual = 1

batalla = 1
while batalla <= num_batallas:
    print(f"=== Batalla {batalla} ===")

    datos_batalla = lineas[linea_actual].strip().split(",")
    j1 = datos_batalla[0].strip()
