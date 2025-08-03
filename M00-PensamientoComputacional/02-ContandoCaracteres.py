'''
Contando caracteres
El programa pedirá una cadena de caracteres y devolverá el número de caracteres.

Restricciones
Asegurate de que devuelve la cadena original
Utiliza la función específica de python para resolverlo

Retos
Si el usuario no introduce nada, el programa le conminará a que escriba algo.
Hazlo sin utilizar la función específica de python
'''

cadena = input("Dime algo: ")

print(f"El numero de caracteres de '{cadena}' es: {len(cadena)}")


#Reto1
while True:
    cad = input("Escribe una cadena: ")

    if cad != "":
        break

print(f"El numero de caracteres de '{cad}' es: {len(cad)}")

#Reto2
while True:
    texto = input("Escribe una texto: ")

    if texto != "":
        break
contador = 0
for caracter in texto:
    contador += 1

print(f"El numero de caracteres de '{texto}' es: {contador}")
