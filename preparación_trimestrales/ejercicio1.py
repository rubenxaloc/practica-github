#Todos están en MB #Ha dicho que en el examen hay un ejercicio de random

import math

x1 = int(input("Introduce x1:"))
x2 = int(input("Introduce x2:"))
y1 = int(input("Introduce y1:"))
y2 = int(input("Introduce y2:"))

distancia = math.sqrt((x2-x1)**2+(y2-y1)**2)
print("Distancia: ", distancia)