'''
Hola Mundo
Hacer un programa que pida el nombre y te salude por tu nombre

Restricciones
Mantener entrada, salida y concatenación separados

Retos
Escribir el programa sin usar variables
Escribir un programa que devuelva diferentes tipos de saludos a diferentes tipos de persona.
'''

#Programa principal
nombre = input("¿Cómo te llamas?")
saludo = f"Hola {nombre}" 
print(saludo)

#Reto1
print("Hola " + input("Dime tu nombre: "))

#Reto2
nom = input("Dime tu nombre: ")
if nom == "Alba":
    print(f"Hey {nom}")
elif nom == "Enol":
    print(f"Buenos dias, {nom}")
elif nom == "Maria":
    print(f"Buenas {nom}")
else:
    print(f"Hola {nom}")