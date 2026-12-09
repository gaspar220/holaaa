import numpy as np

def encontrar_unico(elemento,lista):
    if elemento not in lista:
        lista.append(elemento)

def encontrat(lista,partre):
           partre.pop(0)
           partesl.append(partre) 







arch= open("teatro.txt","r",encoding="utf-8")
linea = arch.readline().strip()

while linea != "":
    partes = linea.split()
    linea = arch.readline().strip()
arch.close()

arch2 = open("reservas.txt","r",encoding="utf-8")
linea2 = arch2.readline().strip()
matriz1 = np.zeros([11,8])

listya = []
partesl = []


while linea2 != "":
    partes2 = linea2.split(";")
    encontrar_unico(partes2[0], listya)
    encontrat(partesl, partes2)
    
    # filas = listya.index(partes[0])
    # columnas = partesl.append(partes)
    
    # matriz[filas][columnas] += 1!
    
    linea2 = arch2.readline().strip()
