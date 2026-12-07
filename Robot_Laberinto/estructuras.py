class Pila:
    """Pila LIFO para retroceder al último estado."""
    def __init__(self):
        self._datos = []
    def agregar(self, valor):
        self._datos.append(valor)
    def sacar(self):
        return self._datos.pop()
    def cima(self):
        return self._datos[-1]
    def __bool__(self):
        return bool(self._datos)


class Cola:
    """Cola enlazada FIFO: inserción y extracción O(1)."""
    class Nodo:
        def __init__(self, dato):
            self.dato, self.sig = dato, None
    def __init__(self):
        self._inicio = self._fin = None
    def agregar(self, valor):
        nodo = self.Nodo(valor)
        if self._fin is None:
            self._inicio = nodo
        else:
            self._fin.sig = nodo
        self._fin = nodo
    def sacar(self):
        if not self:
            raise IndexError('Cola vacía')
        nodo = self._inicio
        self._inicio = nodo.sig
        if self._inicio is None:
            self._fin = None
        return nodo.dato
    def __bool__(self):
        return self._inicio is not None


class ColaPrioridad:
    """Montículo mínimo binario sin heapq. Desempate FIFO."""
    def __init__(self):
        self._datos, self._serie = [], 0
    def agregar(self, prioridad, valor):
        a = self._datos
        a.append((prioridad, self._serie, valor))
        self._serie += 1
        i = len(a) - 1
        while i > 0:
            p = (i - 1) // 2
            if a[p] <= a[i]:
                break
            a[p], a[i] = a[i], a[p]
            i = p
    def sacar(self):
        a = self._datos
        if not a:
            raise IndexError('Cola de prioridad vacía')
        minimo, ultimo = a[0], a.pop()
        if a:
            a[0] = ultimo
            i = 0
            while 2*i+1 < len(a):
                j = 2*i+1
                if j+1 < len(a) and a[j+1] < a[j]:
                    j += 1
                if a[i] <= a[j]:
                    break
                a[i], a[j] = a[j], a[i]
                i = j
        return minimo[2]
    def __bool__(self):
        return bool(self._datos)


def ordenar_insercion(resultados):
    """Ordena por solución, pasos y celdas exploradas; conserva empates."""
    datos = list(resultados)
    def clave(r):
        return (not bool(r.camino), r.pasos, len(r.explorados))
    for i in range(1, len(datos)):
        actual = datos[i]
        j = i - 1
        while j >= 0 and clave(datos[j]) > clave(actual):
            datos[j+1] = datos[j]
            j -= 1
        datos[j+1] = actual
    return datos
