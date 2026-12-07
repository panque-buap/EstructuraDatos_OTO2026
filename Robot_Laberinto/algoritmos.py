from abc import ABC, abstractmethod
from dataclasses import dataclass
from time import perf_counter
import sys
from estructuras import Pila, Cola, ColaPrioridad, ordenar_insercion


@dataclass
class Resultado:
    nombre: str
    camino: list
    explorados: list
    ms: float
    @property
    def pasos(self):
        return len(self.camino)-1 if self.camino else -1


def reconstruir(padres, fin):
    if fin not in padres:
        return []
    camino = []
    while fin is not None:
        camino.append(fin)
        fin = padres[fin]
    return camino[::-1]


class Busqueda(ABC):
    """Interfaz común para comparar estrategias sobre el mismo mapa."""
    @abstractmethod
    def recorrer(self, mapa):
        pass
    def ejecutar(self, mapa):
        t = perf_counter()
        padres, vistos = self.recorrer(mapa)
        ruta = reconstruir(padres, mapa.salida)
        return Resultado(self.nombre, ruta, vistos, (perf_counter()-t)*1000)


class BFS(Busqueda):
    nombre = 'BFS'
    def recorrer(self, mapa):
        cola, padres, vistos = Cola(), {mapa.entrada: None}, []
        cola.agregar(mapa.entrada)
        while cola:
            actual = cola.sacar()
            vistos.append(actual)
            if actual == mapa.salida:
                break
            for vecino in mapa.vecinos(actual):
                if vecino not in padres:
                    padres[vecino] = actual
                    cola.agregar(vecino)
        return padres, vistos


class DFS(Busqueda):
    nombre = 'DFS iterativo'
    def recorrer(self, mapa):
        padres, vistos = {mapa.entrada: None}, [mapa.entrada]
        pila = Pila()
        pila.agregar((mapa.entrada, iter(mapa.vecinos(mapa.entrada))))
        while pila:
            actual, vecinos = pila.cima()
            if actual == mapa.salida:
                break
            vecino = next(vecinos, None)
            if vecino is None:
                pila.sacar()
            elif vecino not in padres:
                padres[vecino] = actual
                vistos.append(vecino)
                pila.agregar((vecino, iter(mapa.vecinos(vecino))))
        return padres, vistos


class DFSRecursivo(Busqueda):
    nombre = 'DFS recursivo'
    def recorrer(self, mapa):
        padres, vistos = {}, []
        def visitar(actual, padre):
            padres[actual] = padre
            vistos.append(actual)
            if actual == mapa.salida:
                return True
            for vecino in mapa.vecinos(actual):
                if vecino not in padres and visitar(vecino, actual):
                    return True
            return False
        # El máximo de celdas es 2500; restaurar el límite tras la búsqueda.
        limite = sys.getrecursionlimit()
        try:
            sys.setrecursionlimit(max(limite, mapa.filas*mapa.columnas+200))
            visitar(mapa.entrada, None)
        finally:
            sys.setrecursionlimit(limite)
        return padres, vistos


def manhattan(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])


class AEstrella(Busqueda):
    nombre = 'A*'
    def prioridad(self, g, h):
        return g+h
    def recorrer(self, mapa):
        cola = ColaPrioridad()
        padres, costos = {mapa.entrada: None}, {mapa.entrada: 0}
        cerrados, vistos = set(), []
        cola.agregar(self.prioridad(0, manhattan(mapa.entrada,mapa.salida)), mapa.entrada)
        while cola:
            actual = cola.sacar()
            if actual in cerrados:
                continue
            cerrados.add(actual)
            vistos.append(actual)
            if actual == mapa.salida:
                break
            for vecino in mapa.vecinos(actual):
                nuevo = costos[actual]+1
                if vecino not in cerrados and nuevo < costos.get(vecino, float('inf')):
                    costos[vecino] = nuevo
                    padres[vecino] = actual
                    cola.agregar(self.prioridad(nuevo,manhattan(vecino,mapa.salida)), vecino)
        return padres, vistos


class Greedy(AEstrella):
    nombre = 'Greedy'
    def prioridad(self, g, h):
        return h


def comparar(mapa):
    return ordenar_insercion(a.ejecutar(mapa) for a in (BFS(), DFS(), DFSRecursivo(), Greedy(), AEstrella()))
