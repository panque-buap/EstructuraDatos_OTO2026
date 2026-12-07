#Estructuras de control

# variableCondicion = False

# if (variableCondicion):
#     print("La variableCondicion es Verdadera")
# else:
#     print("La variableCondicion es Falsa")

# temperaturaSalon = int(input("Ingresa la temperatura"))

# if temperaturaSalon >= 40:
#     print("Encender aire acondicionado")
# elif (temperaturaSalon<40 and temperaturaSalon>=20):
#     print("Mantener caso anterior")
# else:
#     print("Apagar aire acondicionado")

#Switch case en Python se llama match y funciona de la siguiente manera:

# valorVariable = int(input("Ingrese un numero entero: "))
# match valorVariable:
#     case 1:
#         print("CASO 1")
#     case 2:
#         print("CASO 2")
#     case 3:
#         print("CASO 3")

#En Python al igual en en muchos otros lenguajes de programación
#podemos anidar condicionales

#Ejemplo para vender boletos
#Dar descuento a quienes tienen menos de 12 años 
# edad = int(input("Ingrese edad:"))
# genero = input("ingrese genero:")
# if (edad<12):
#     print("Regalas boleto")
#     if (genero == "femenino"):
#         print("Regalar torta con frutsi")

#Estructuras de control ciclicas o iterativas

print(range(5))
#La funcion range permite generar valores enteros
#en base a la siguiente sintaxis
# range(valorInicial_Cerrado, valorFinalAbierto, pasos o secuencia)

for indice in range(10,21,2):
    print(indice)

listaColores = ["rosa", "azul", "naranja", "amarillo", "verde"]

# for indice in range(5):
#     print(listaColores[indice])
    
# for color in listaColores:
#     print(color)

#Estructura de control por condicion while
numero = int(input("Ingrese numero"))

while (numero>10):
    print("Numero mayor que diez")
    
#En programación existen operadores
#+, - , *, /
# <, >, ==, >=, <=
#= 
# not, and, or

#Cuidado con el tipado dinamico en Python no siempre ayuda
# variableNum1 = "2"
# variableNum1 = int(variableNum1)
# variableNum2 = 5
# print(variableNum1*variableNum2)
