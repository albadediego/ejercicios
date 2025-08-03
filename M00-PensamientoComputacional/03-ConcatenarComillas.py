'''
Imprimiendo comillas
Construir un programa que pida una cita y un autor y devuelva una única cadena con la cita entre comillas y el autor.

Restricciones
No usar format ni % ni fstring. Hacerlo concatenando cadenas y escapando caracteres
'''

cita = input("Dime una cita: ")
autor = input("Escribe el autor: ")

print('"' + cita + '".' + ' Autor: "' + autor + '"')