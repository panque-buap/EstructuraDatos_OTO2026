import random
from estructuras import Pila


class Laberinto:
    """Matriz de pasillos (0) y muros (1), con entrada y salida fijas."""
    def __init__(self, filas, columnas, semilla=None, dificultad=35):
        if not (10 <= filas <= 50 and 10 <= columnas <= 50):
            raise ValueError('Filas y columnas deben estar entre 10 y 50')
        if not 10 <= dificultad <= 65:
            raise ValueError('Dificultad entre 10 y 65')
        self.filas, self.columnas = filas, columnas
        self.semilla = random.SystemRandom().randrange(2**32) if semilla is None else semilla
        self.dificultad = dificultad
        self.entrada, self.salida = (0, 0), (filas-1, columnas-1)
        self._matriz = [[1]*columnas for _ in range(filas)]
        self._generar()

    def _generar(self):
        # Tallado DFS sobre celdas separadas por un muro; conecta todos los cuartos.
        rng = random.Random(self.semilla)
        pila = Pila()
        pila.agregar(self.entrada)
        self._matriz[0][0] = 0
        while pila:
            f, c = pila.cima()
            opciones = [(f+df, c+dc) for df, dc in ((2,0),(-2,0),(0,2),(0,-2))
                        if 0 <= f+df < self.filas and 0 <= c+dc < self.columnas
                        and self._matriz[f+df][c+dc] == 1]
            if not opciones:
                pila.sacar()
                continue
            nf, nc = rng.choice(opciones)
            self._matriz[(f+nf)//2][(c+nc)//2] = 0
            self._matriz[nf][nc] = 0
            pila.agregar((nf,nc))
        # Las dimensiones pares requieren enlazar la esquina final con el último cuarto.
        f, c = (self.filas-1)//2*2, (self.columnas-1)//2*2
        while f < self.filas-1:
            f += 1
            self._matriz[f][c] = 0
        while c < self.columnas-1:
            c += 1
            self._matriz[f][c] = 0
        # Abrir muros con dos vecinos libres crea rutas alternativas sin aislar celdas.
        muros = [(f,c) for f in range(self.filas) for c in range(self.columnas)
                 if self._matriz[f][c] and len(list(self.vecinos((f,c)))) >= 2]
        rng.shuffle(muros)
        for f,c in muros:
            if rng.randrange(100) < 70-self.dificultad:
                self._matriz[f][c] = 0

    def libre(self, punto):
        f,c = punto
        return 0 <= f < self.filas and 0 <= c < self.columnas and self._matriz[f][c] == 0

    def vecinos(self, punto):
        f,c = punto
        for df,dc in ((0,1),(1,0),(0,-1),(-1,0)):
            vecino = (f+df,c+dc)
            if self.libre(vecino):
                yield vecino

    def texto(self, camino=(), explorados=()):
        ruta, vistos = set(camino), set(explorados)
        return '\n'.join(''.join('E' if (f,c)==self.entrada else 'S' if (f,c)==self.salida
            else '#' if not self.libre((f,c)) else '*' if (f,c) in ruta
            else '.' if (f,c) in vistos else ' ' for c in range(self.columnas)) for f in range(self.filas))
