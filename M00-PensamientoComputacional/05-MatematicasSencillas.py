'''
Operaciones aritméticas

Escribe un programa que pida dos números y que devuelva su suma, resta, producto y división.

Restricciones

1. Convertir las cadenas de entrada en números
2. Separar convenientemente la entrada, transformación de cadena en números y salida separados
3. Crea una única sentencia de salida con los saltos de línea adecuados (sólo un print)

Retos
Controla que las entradas sean números de forma que el programa no avance si no se introduce un número
No permitas introducir números negativos
'''

num1 = int(input("Escribe un primer numero: "))
num2 = int(input("Escribe un segundo numero: "))

if num1 >= 0 and num2 >= 0:
    suma = num1 + num2
    resta = num1 - num2
    producto = num1 * num2
    division = num1 / num2
    print(f" La suma es: {suma} \n La resta es: {resta} \n La multiplicacion es: {producto} \n La division es: {division}")
else:
    print("Introduce un numero positivo")

