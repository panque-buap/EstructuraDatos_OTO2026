import random
import time

class Sensor:
    def __init__(self, codigo, mensurando, unidad, minimo, maximo):
        self.codigo = codigo
        self.mensurando = mensurando
        self.unidad = unidad
        self.minimo = minimo
        self.maximo = maximo
        self.lectura = 0
        self.timestamp = ""

    def registrar(self):
        if self.mensurando == "Monoxido de carbono":
            self.lectura = random.uniform(0, 20)

        elif self.mensurando == "Humo":
            self.lectura = random.uniform(0, 10)

        elif self.mensurando == "Presencia":
            self.lectura = random.randint(0, 1)

        self.timestamp = time.strftime("%d/%m/%Y %H:%M:%S")

        print(self.mensurando + ":",
              round(self.lectura, 2),
              self.unidad,
              "-",
              self.timestamp)

        if self.lectura < self.minimo or self.lectura > self.maximo:
            self.alerta()

    def alerta(self):
        print("ALERTA: El sensor de", self.mensurando,
              "esta fuera de rango.")

    def esta_fuera_de_rango(self):
        return self.lectura < self.minimo or self.lectura > self.maximo


class Actuador:
    def __init__(self, codigo, nombre):
        self.codigo = codigo
        self.nombre = nombre
        self.__estado = False

    def activar(self):
        self.__estado = True

    def desactivar(self):
        self.__estado = False

    def mostrarEstado(self):
        if self.__estado:
            return "ENCENDIDO"
        else:
            return "APAGADO"


class CentroMonitoreo:
    def __init__(self, nombre, max_sensores):
        self.nombre = nombre
        self.max_sensores = max_sensores
        self.sensores = []
        self.actuadores = []

    def codigoExiste(self, codigo):
        for sensor in self.sensores:
            if sensor.codigo == codigo:
                return True

        for actuador in self.actuadores:
            if actuador.codigo == codigo:
                return True

        return False

    def agregarSensor(self, sensor):
        if len(self.sensores) >= self.max_sensores:
            print("No se pueden agregar mas sensores.")
            return

        if self.codigoExiste(sensor.codigo):
            print("Error: ya existe un dispositivo con ese codigo.")
            return

        self.sensores.append(sensor)
        print("Sensor agregado:", sensor.mensurando)

    def quitarSensor(self, codigo):
        for sensor in self.sensores:
            if sensor.codigo == codigo:
                self.sensores.remove(sensor)
                print("Sensor eliminado:", codigo)
                return

        print("No se encontro el sensor.")

    def agregarActuador(self, actuador):
        if self.codigoExiste(actuador.codigo):
            print("Error: ya existe un dispositivo con ese codigo.")
            return

        self.actuadores.append(actuador)
        print("Actuador agregado:", actuador.nombre)

    def quitarActuador(self, codigo):
        for actuador in self.actuadores:
            if actuador.codigo == codigo:
                self.actuadores.remove(actuador)
                print("Actuador eliminado:", codigo)
                return

        print("No se encontro el actuador.")

    def buscarSensor(self, nombre):
        for sensor in self.sensores:
            if sensor.mensurando == nombre:
                return sensor
        return None

    def buscarActuador(self, nombre):
        for actuador in self.actuadores:
            if actuador.nombre == nombre:
                return actuador
        return None

    def revisarSensores(self):
        print("\nLECTURAS DE LOS SENSORES")

        for sensor in self.sensores:
            sensor.registrar()

    def revisarActuadores(self):
        print("\nESTADO DE LOS ACTUADORES")

        for actuador in self.actuadores:
            print(actuador.nombre + ":", actuador.mostrarEstado())

    def automatizar(self):
        sensor_presencia = self.buscarSensor("Presencia")
        sensor_co = self.buscarSensor("Monoxido de carbono")
        sensor_humo = self.buscarSensor("Humo")

        luces = self.buscarActuador("Interruptor de luces")
        ventilador = self.buscarActuador("Ventilador")
        alarma = self.buscarActuador("Alarma")

        if sensor_presencia is not None and luces is not None:
            if sensor_presencia.lectura == 1:
                luces.activar()
            else:
                luces.desactivar()

        if sensor_co is not None and ventilador is not None:
            if sensor_co.lectura > 10:
                ventilador.activar()
            else:
                ventilador.desactivar()

        if sensor_humo is not None and alarma is not None:
            if sensor_humo.lectura > 5:
                alarma.activar()
            else:
                alarma.desactivar()

    def comprobarSistema(self):
        tiene_humo = self.buscarSensor("Humo")
        tiene_co = self.buscarSensor("Monoxido de carbono")
        tiene_presencia = self.buscarSensor("Presencia")

        tiene_ventilador = self.buscarActuador("Ventilador")
        tiene_alarma = self.buscarActuador("Alarma")
        tiene_luces = self.buscarActuador("Interruptor de luces")

        if tiene_humo is None:
            print("FALTA EL SENSOR DE HUMO.")

        if tiene_co is None:
            print("FALTA EL SENSOR DE MONOXIDO DE CARBONO.")

        if tiene_presencia is None:
            print("FALTA EL SENSOR DE PRESENCIA.")

        if tiene_ventilador is None:
            print("FALTA EL VENTILADOR.")

        if tiene_alarma is None:
            print("FALTA LA ALARMA.")

        if tiene_luces is None:
            print("FALTA EL INTERRUPTOR DE LUCES.")


centro = CentroMonitoreo("Centro de Monitoreo del Tunel", 10)

sensor_humo = Sensor(
    "S01",
    "Humo",
    "nivel",
    0,
    5
)

sensor_co = Sensor(
    "S02",
    "Monoxido de carbono",
    "ppm",
    0,
    10
)

sensor_presencia = Sensor(
    "S03",
    "Presencia",
    "autos",
    0,
    1
)

ventilador = Actuador(
    "A01",
    "Ventilador"
)

alarma = Actuador(
    "A02",
    "Alarma"
)

luces = Actuador(
    "A03",
    "Interruptor de luces"
)

centro.agregarSensor(sensor_humo)
centro.agregarSensor(sensor_co)
centro.agregarSensor(sensor_presencia)

centro.agregarActuador(ventilador)
centro.agregarActuador(alarma)
centro.agregarActuador(luces)


print("\n======================================")
print("CENTRO DE MONITOREO INICIADO")
print("======================================")

centro.comprobarSistema()

while True:

    print("\n--------------------------------------")
    print("NUEVA LECTURA")
    print("--------------------------------------")

    centro.revisarSensores()

    centro.automatizar()

    centro.revisarActuadores()

    print("\nEsperando 10 segundos...")
    time.sleep(10)