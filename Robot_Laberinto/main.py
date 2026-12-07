import argparse
from laberinto import Laberinto
from algoritmos import comparar
from reportes import resumen, guardar


def pedir(nombre, minimo, maximo, defecto):
    while True:
        try:
            valor = int(input(f'{nombre} ({minimo}-{maximo}) [{defecto}]: ') or defecto)
            if minimo <= valor <= maximo:
                return valor
        except ValueError:
            pass
        print('Entrada incorrecta. Intenta otra vez.')


def main():
    p = argparse.ArgumentParser(description='Robot autónomo simulado en un laberinto')
    p.add_argument('--gui', action='store_true')
    p.add_argument('--filas', type=int)
    p.add_argument('--columnas', type=int)
    p.add_argument('--semilla', type=int)
    p.add_argument('--dificultad', type=int, default=35)
    a = p.parse_args()
    if a.gui:
        from interfaz import iniciar
        iniciar()
        return
    try:
        f = a.filas if a.filas is not None else pedir('Filas',10,50,20)
        c = a.columnas if a.columnas is not None else pedir('Columnas',10,50,20)
        mapa = Laberinto(f,c,a.semilla,a.dificultad)
        print('E: entrada | S: salida | #: muro | .: explorada | *: ruta')
        print(mapa.texto())
        resultados = comparar(mapa)
        for r in resultados:
            print('\n'+r.nombre+'\n'+mapa.texto(r.camino,r.explorados))
        print(resumen(mapa,resultados))
        print('Reporte:',guardar(mapa,resultados))
    except (ValueError, OSError) as e:
        p.exit(1, f'Error: {e}\n')


if __name__ == '__main__':
    main()
