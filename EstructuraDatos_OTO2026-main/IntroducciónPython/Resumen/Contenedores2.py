#Contenedores (predeterminados) en Python

#Un contenedor es una estructura de datos 
#Los contenedores pre construidos en Python son los siguientes:

#Lista
#Es una estructura de datos de tipo lineal
#Tiene las siguientes características
# 1.- Los tipos de datos que almacena pueden ser de diferentes tipos
# 2.- Es mutable (es decir puede cambiar de valor)
# 3.- Es ordenada (podemos acceder a sus valores en base a indices)
# 4.- Permite tener valores duplicados

list1 = ["Hola", 2, True]

#En las estructuras de datos nosotros podemos utilizar operaciones
#Por ejemplo en una lista en Python podemos acceder a un dato
#de la siguiente manera

datoExtraido = list1[1]
print(datoExtraido)

list2 = list(["Hola", 2, True])

list1[1] = 7
print(list1)

listaCompleja = ["Hola", 7.5, ["Adios", 2, True]]
print(listaCompleja[2])
print(listaCompleja[2][1])

print(type(listaCompleja))

#La segunda estructura de datos predeterminada en Python
#se conoce como tupla

#Las características de una tupla son las siguientes:
# 1.- Los tipos de datos que almacena pueden ser de diferentes tipos
# 2.- Es NO mutable (es decir puede cambiar de valor)
# 3.- Es ordenada (podemos acceder a sus valores en base a indices)
# 4.- Permite tener valores duplicados

tupla = ("Hola", 2, 2, True)
print(tupla)

print(tupla[0])
# tupla[0] = "Adios"
tupla = ("Adios", 2, 2, True)
print(tupla)

tupla1 = tuple(["Adios", 2, 2, True])

#La tercer estructura de datos predeterminada (contenedor)
#se conoce como conjunto (en inglés set)
#Las características de un conjunto son las siguientes:
# 1.- Los tipos de datos que almacena pueden ser de diferentes tipos
# 2.- Es NO mutable (es decir NO puede cambiar de valor)
#Sin embargo, si podemos eliminar y añadir datos 
# 3.- Es NO ordenada (NO podemos acceder a sus valores en base a indices)
# 4.- NO Permite tener valores duplicados

conjunto = {"Hola", 2, 2, 2, True}
print(conjunto)

# conjunto[0] = "adios"
# print(conjunto[0])

conjunto.add("orange")
# print(conjunto[1])

conjunto2 = set(["Adios", 7.5, False])
print(conjunto2)

#La cuarta y última estructura de datos predeterminada de Python
#(contenedor) se conoce como diccionario

#Un diccionario hace alusión a la palabra del idioma humano
#es decir es una especia de libro en donde una palabra tiene un
#significado

#En python al diccionario se le conoce como estructura de datos
#llave - valor 
#Las características de un diccionario son las siguientes:
# - 1.- Los tipos de datos que almacena pueden ser de diferentes tipos
# - 2.- Es mutable (es decir puede cambiar de valor)
# 3.- Es ordenada (podemos acceder a sus valores en base a letras)
# 4.- NO Permite tener valores duplicados

diccionario = { "oso":"animal grande y peludo",
                "gato": "animal chiquito y peludo",
                "banco": "1.- el del dinero, 2.- el de sentarse"
        }
print(diccionario)

diccionario2 = {
    1: "numero1",
    2: "numero2",
    3: "numero3"
}
print(diccionario2)

diccionario["oso"] = "Animal grande, peludo y que le gusta el salmón"
print(diccionario)

print(diccionario["gato"])

diccionario3 = dict([(1,"a"), (2,"b")])
print(diccionario3)