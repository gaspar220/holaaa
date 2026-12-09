import numpy as np


def buscar_agregar(lista, elemento):
    if not elemento in lista:
        lista.append(elemento)
    return lista.index(elemento)


def cargar_factores(nombre_archivo, tipos, condados, matriz_factores):
    arch = open(nombre_archivo, "r", encoding="utf-8")
    linea = arch.readline().strip()

    while linea != "":
        partes = linea.split(",")
        tipo = partes[0]
        condado = partes[1]
        factor = float(partes[2])

        fila = buscar_agregar(tipos, tipo)
        col = buscar_agregar(condados, condado)
        matriz_factores[fila][col] = factor

        linea = arch.readline().strip()

    arch.close()


def mejor_condado_auto(fila_tipo, col_origen, valor, cant_condados, matriz_factores):
    mejor_col = -1
    mejor_monto = -1

    for col in range(cant_condados):
        monto = valor * matriz_factores[fila_tipo][col]
        if col != col_origen:
            monto = monto * 1.05
        if monto > mejor_monto:
            mejor_monto = monto
            mejor_col = col

    return mejor_col


def calcular_venta_auto(fila_tipo, col_origen, col_venta, valor, matriz_factores):
    monto = valor * matriz_factores[fila_tipo][col_venta]
    if col_venta != col_origen:
        monto = monto * 1.05
    return monto


def mejor_condado_mercancia(fila_tipo, col_origen, cant_condados, matriz_factores):
    mejor_col = -1
    mejor_factor = -1

    for col in range(cant_condados):
        if col != col_origen:
            factor = matriz_factores[fila_tipo][col]
            if factor > mejor_factor:
                mejor_factor = factor
                mejor_col = col

    return mejor_col


def ordenar_condados(condados, recaudacion):
    n = len(condados)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if recaudacion[j] > recaudacion[i]:
                aux_rec = recaudacion[i]
                recaudacion[i] = recaudacion[j]
                recaudacion[j] = aux_rec

                aux_cond = condados[i]
                condados[i] = condados[j]
                condados[j] = aux_cond
            elif recaudacion[j] == recaudacion[i]:
                if condados[j] < condados[i]:
                    aux_cond = condados[i]
                    condados[i] = condados[j]
                    condados[j] = aux_cond


tipos = []
condados = []
matriz_factores = np.zeros([7, 5])

cargar_factores("factores.txt", tipos, condados, matriz_factores)

cant_condados = len(condados)
recaudacion = []
for i in range(cant_condados):
    recaudacion.append(0)

total_ingresos = 0
solo_localizador = 0
solo_dano = 0
ambas_razones = 0

arch = open("actividades.txt", "r", encoding="utf-8")
linea = arch.readline().strip()

while linea != "":
    partes = linea.split(",")

    if len(partes) == 5:
        cond_origen = partes[1]
        valor = float(partes[2])
        localizador = partes[3]
        dano = float(partes[4])

        tiene_loc = (localizador != "Ninguno")
        muy_danado = (dano > 80)

        if tiene_loc and muy_danado:
            ambas_razones = ambas_razones + 1
        elif tiene_loc:
            solo_localizador = solo_localizador + 1
        elif muy_danado:
            solo_dano = solo_dano + 1
        else:
            fila_tipo = tipos.index("Auto")
            col_origen = condados.index(cond_origen)
            col_venta = mejor_condado_auto(
                fila_tipo, col_origen, valor, cant_condados, matriz_factores)
            ingreso = calcular_venta_auto(
                fila_tipo, col_origen, col_venta, valor, matriz_factores)
            total_ingresos = total_ingresos + ingreso
            recaudacion[col_venta] = recaudacion[col_venta] + ingreso

    elif len(partes) == 2:
        tipo_tesoro = partes[0]
        cond_origen = partes[1]

        fila_tipo = tipos.index(tipo_tesoro)
        col_venta = condados.index(cond_origen)
        ingreso = matriz_factores[fila_tipo][col_venta]
        total_ingresos = total_ingresos + ingreso
        recaudacion[col_venta] = recaudacion[col_venta] + ingreso

    elif len(partes) == 3:
        tipo_mercancia = partes[0]
        cond_origen = partes[1]
        peso = float(partes[2])

        fila_tipo = tipos.index(tipo_mercancia)
        col_origen = condados.index(cond_origen)
        col_venta = mejor_condado_mercancia(
            fila_tipo, col_origen, cant_condados, matriz_factores)
        ingreso = (peso * matriz_factores[fila_tipo][col_venta]) * 0.9
        total_ingresos = total_ingresos + ingreso
        recaudacion[col_venta] = recaudacion[col_venta] + ingreso

    linea = arch.readline().strip()

arch.close()

ordenar_condados(condados, recaudacion)

print("Valor total de ingresos percibidos: $", round(total_ingresos))

print("\nRecaudación por condado de venta (descendente):")
for i in range(cant_condados):
    print(condados[i], ": $", round(recaudacion[i]))

no_vendidos = solo_localizador + solo_dano + ambas_razones
if no_vendidos > 0:
    porc_localizador = 100.0 * solo_localizador / no_vendidos
    porc_dano = 100.0 * solo_dano / no_vendidos
    porc_ambas = 100.0 * ambas_razones / no_vendidos

    print("\nDistribución de vehículos no vendidos (Total no vendidos:", no_vendidos, "):")
    print("- Solo por localizador:", round(porc_localizador, 2), "%")
    print("- Solo por daño superior al 80%:", round(porc_dano, 2), "%")
    print("- Por ambas razones:", round(porc_ambas, 2), "%")
