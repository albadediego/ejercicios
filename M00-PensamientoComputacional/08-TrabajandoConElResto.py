'''
Repartiendo pizza
Escribir un programa que sabiendo cuantas personas hay en una reunión y cuantas pizzas se han comprado, queriendo que cada persona tenga una porción de cada pizza. La pizza sólo puede dividirse en un número par de porciones

¿Número de personas? 7
¿Número de pizzas? 3

7 personas con 3 pizzas
Cada persona toma 3 piezas
Sobran 3 porciones

Retos
Asegurar que la entrada es numerica, positiva y entera. En otro caso impedir que el usuario continue
Escribir los mensajes de salida con formato singular/plural adecuado
'''

while True:
    personas = input("¿Número de personas? ")
    if personas.isdigit() and int(personas) > 0:
        personas = int(personas)
        break
    print("Por favor, introduce un número entero positivo.")

while True:
    pizzas = input("¿Número de pizzas? ")
    if pizzas.isdigit() and int(pizzas) > 0:
        pizzas = int(pizzas)
        break
    print("Por favor, introduce un número entero positivo.")

porcionesNecesarias = personas * pizzas

if personas % 2 == 0:
    porcionesPizza = personas
else:
    porcionesPizza = personas + 1

porcionesDisponibles = pizzas * porcionesPizza
porcionesSobrantes = porcionesDisponibles - porcionesNecesarias

if personas == 1:
    personaMsj = "persona"
else:
    personaMsj = "personas"

if pizzas == 1:
    pizzaMsj = "pizza"
else:
    pizzaMsj = "pizzas"

if porcionesSobrantes == 1:
    porcionMsj = "porcion"
else:
    porcionMsj = "porciones"

print(f" {personas} {personaMsj} con {pizzas} {pizzaMsj} \n Cada persona toma {pizzas} piezas \n Sobran {porcionesSobrantes} {porcionMsj}")

