import random


class Dado:
    def __init__(self):
        self.valor = 0

    def lanzar(self):
        self.valor = random.randint(1, 6)
        return self.valor


class Jugador:
    def __init__(self, nombre, contador=10):
        self.nombre = nombre
        self.contador = contador
        self.dado = Dado()

    def lanzar_dado(self):
        return self.dado.lanzar()

    def ganar_round(self):
        self.contador -= 1

    def perder_round(self):
        self.contador += 1

    def mostrar_contador(self):
        return self.contador


class JugadorHumano(Jugador):
    def __init__(self, nombre):
        super().__init__(nombre, 1)


class JugadorComputadora(Jugador):
    def __init__(self, nombre):
        super().__init__(nombre, 10)


class Juego:
    def __init__(self):
        self.jugador1 = JugadorHumano("Jugador Humano")
        self.jugador2 = JugadorComputadora("Computadora")
        self.round = 0
        self.activo = False

    def iniciar_juego(self):
        self.activo = True
        print("\n==============================")
        print("       INICIO DEL JUEGO")
        print("==============================")
        print("Jugador Humano comienza con:", self.jugador1.contador)
        print("Computadora comienza con:", self.jugador2.contador)

    def iniciar_round(self):
        self.round += 1
        print("\n------------------------------")
        print("Inicia el round", self.round)
        print("------------------------------")

    def lanzar_dados(self):
        dado1 = self.jugador1.lanzar_dado()
        dado2 = self.jugador2.lanzar_dado()

        print(self.jugador1.nombre, "sacó:", dado1)
        print(self.jugador2.nombre, "sacó:", dado2)

    def determinar_ganador(self):
        dado1 = self.jugador1.dado.valor
        dado2 = self.jugador2.dado.valor

        if dado1 > dado2:
            return self.jugador1
        elif dado2 > dado1:
            return self.jugador2
        else:
            return None

    def actualizar_contadores(self, ganador):
        if ganador is None:
            print("El round terminó en empate.")
        elif ganador == self.jugador1:
            print("Ganó el round:", self.jugador1.nombre)
            print("Perdió el round:", self.jugador2.nombre)
            self.jugador1.ganar_round()
            self.jugador2.perder_round()
        else:
            print("Ganó el round:", self.jugador2.nombre)
            print("Perdió el round:", self.jugador1.nombre)
            self.jugador2.ganar_round()
            self.jugador1.perder_round()

    def mostrar_contadores(self):
        print("\nContadores actuales:")
        print(self.jugador1.nombre, ":", self.jugador1.contador)
        print(self.jugador2.nombre, ":", self.jugador2.contador)

    def verificar_fin(self):
        if self.jugador1.contador <= 0 or self.jugador2.contador <= 0:
            self.activo = False
            return True
        return False

    def mostrar_resultado(self):
        print("\n==============================")
        print("        FIN DEL JUEGO")
        print("==============================")

        if self.jugador1.contador <= 0:
            print("¡Ganó el", self.jugador1.nombre, "!")
        elif self.jugador2.contador <= 0:
            print("¡Ganó la", self.jugador2.nombre, "!")


    def jugar(self):
        self.iniciar_juego()

        while self.activo:
            self.iniciar_round()
            self.lanzar_dados()

            ganador = self.determinar_ganador()
            self.actualizar_contadores(ganador)
            self.mostrar_contadores()

            if self.verificar_fin():
                self.mostrar_resultado()


juego = Juego()
juego.jugar()