'''
Pintando el techo
5 litros de pintura dan para pintar 100 metros cuadrados de techo. 
Teniendo esto en cuenta haz un programa que diga cuantos botes de 5 litros de pintura hay que 
comprar para pintar un techo de anchura y profundidad informada por el usuario (en metros). 
Devuelve el número de botes suficiente y por supuesto en números enteros.

Necesitarás 12 litros para pintar 240 metros cuadrados de techo.
Debes comprar 3 botes de pintura.

Restricciones
Utiliza una constante para calcular la conversión botes de pintura/metros de techo
Asegurate de comprar un número entero de botes de pintura suficiente (el siguiente número entero) pero no de más

Retos
Revisar que la entrada sean números positivos. Si no es así no dejar que el usuario continue
'''
import math

metrosBote = 100
litrosBote = 5

while True:
    ancho = input("¿Ancho del techo(en metros)? ")
    if ancho.isdigit() and float(ancho) > 0:
        ancho = float(ancho)
        break
    print("Por favor, introduce un número entero positivo.")

while True:
    profundidad = input("Profundidad del techo(en metros)? ")
    if profundidad.isdigit() and float(profundidad) > 0:
        profundidad = float(profundidad)
        break
    print("Por favor, introduce un número entero positivo.")

areaTechoRectangular = ancho * profundidad

litrosNecesarios = (areaTechoRectangular / metrosBote) * litrosBote
numBotes = math.ceil(litrosNecesarios / litrosBote)

if numBotes > 1:
    boteMsj = "botes"
else:
    boteMsj = "bote"

print(f" Necesitarás {litrosNecesarios} litros para pintar {areaTechoRectangular} m2 de techo. \n Debes comprar {numBotes} {boteMsj} de pintura")