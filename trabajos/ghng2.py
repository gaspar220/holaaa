
def abrir_archivo():
    # Subprograma para solicitar nombre y abrir archivo
    nombre = input("Ingrese el nombre del archivo: ")
    archivo = open(nombre + ".txt", encoding="utf-8")
    return archivo

def calcular_y_mostrar_promedios(archivo):
    # Subprograma para promedios y mostrar por consola
    suma_tiempos = 0
    contador = 0

    for linea in archivo:
        linea = linea.strip()
        if linea == "":
            continue
        
        # Separamos la línea por las comas
        datos = linea.split(",")
        
        # El tiempo es el dato en la posición 6 (el último)
        tiempo = int(datos[6])

        # FILTRO: Solo considerar si logró completar el escape room (tiempo != -1)
        if tiempo != -1:
            suma_tiempos = suma_tiempos + tiempo
            contador = contador + 1
    
    archivo.close()

    # Calcular y redondear
    if contador > 0:
        promedio = suma_tiempos / contador
        # Usamos round(promedio) como pide la instrucción
        print("El promedio de tiempo de los que completaron es:", round(promedio))
    else:
        print("No hay registros de escapes completados.")

# --- Programa Principal ---
archivo_ayudantia = abrir_archivo()
calcular_y_mostrar_promedios(archivo_ayudantia)