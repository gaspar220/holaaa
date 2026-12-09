import numpy as np 
import random 
def ficha_aleatoria(): 
    return random.choice(["A", "B", "C", "D", "a", "b", "c", "d"]) 

op = int(input("largo de tablero?: "))

matriz = np.zeros([4,op])

carriles = ["A","B","C","D"]


for i in range(len(carriles)):
    matriz[i] = (carriles[i])
    for j in range(op):
        matriz[i][j] += 1