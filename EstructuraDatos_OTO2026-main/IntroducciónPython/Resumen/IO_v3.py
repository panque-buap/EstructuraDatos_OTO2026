#Este es el primer ejercicio de Python
#en donde se muestra la capacidad de 
#colocar un dato de entrada y uno de salida

print("Hola Mundo")

#Vamos sa realizar un programa que pida el nombre
# y la edad de una persona
#Posteriormente le tendra que dar una bienvenida y mencionar
#su nombre y edad

edad = int(input("Ingrese por favor su edad: "))
nombre = input("Ingrese por favor su nombre: ")

print("Bienvenido")
print("Su nombre es: ", nombre)
print("Su edad es: ", edad)

print(type(edad))
print(type(nombre))

print("Ejemplo ")
print("con salto de linea")

print("Ejemplo ", end="")
print("sin salto de linea")

num1 = 2
num2 = 3
num3 = 5

# print(num1)
# print(num2)
# print(num3)

print(num1, num2, num3)
print(num1, num2, num3, sep="")

#Uso de la f en print
#la f en print significa print con formato

variable1 = "Enrique"
variable2 = "profesor"
variable3 = "BUAP"

print("Enrique es profesor de la BUAP")
print(variable1, "es", variable2, "de la", variable3)
print(f"{variable1} es {variable2} de la {variable3}")
print("{} es {} de la {}".format(variable1, variable2, variable3))

cadena = "Buenos_días señor sol"
print(cadena)
print(cadena[0])
print(cadena[10])
print(cadena[-1])
print(cadena[2:4])
print(cadena[2:7:2])