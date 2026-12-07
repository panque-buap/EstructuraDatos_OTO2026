import random

contador = 0
lista = []

while contador < 10:
    numero = random.randint(1, 100)
    lista.append(numero)
    contador += 1

print(lista)