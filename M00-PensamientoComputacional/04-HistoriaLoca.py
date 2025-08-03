'''
Concatenando cadenas
Crear un programa que pida nombre, verbo, adverbio y adjetivo y con ellos construya una historia. Utilizar una plantilla con los huecos donde colocar el nombre, el verbo, el adverbio y el adjetivo. Eligiendo bien la plantilla la frase puede resultar absurda y hasta graciosa.

Restricciones
Utilizar un solo print en el programa
Hacer una versión utilizando substitucion

Retos
Introducir más datos para complicar y aumentar la historia
Construye una historia del estilo de los libros de Construye tu propia aventura de forma que la historia derive según se elija una u otra opción.
'''

nombre = input("Introduce un nombre: ")
verbo = input("Introduce un verbo: ")
adverbio = input("Introduce un adverbio: ")
adjetivo = input("Introduce un adjetivo: ")

print(f"{nombre} {verbo} {adverbio} {adjetivo}")