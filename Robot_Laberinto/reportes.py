from datetime import datetime
from pathlib import Path


def resumen(mapa, resultados):
    encabezado = f'Laberinto {mapa.semilla:08X} | {mapa.filas} x {mapa.columnas} | dificultad {mapa.dificultad}\nEntrada {mapa.entrada} | Salida {mapa.salida}\n'
    tabla = ['Algoritmo             Pasos   Exploradas         ms', '-'*53]
    for r in resultados:
        tabla.append(f'{r.nombre:<20} {r.pasos:>6} {len(r.explorados):>11} {r.ms:>10.4f}')
    return encabezado+'\n'.join(tabla)


def guardar(mapa, resultados, carpeta=None):
    carpeta = Path(carpeta) if carpeta is not None else Path(__file__).parent/'reportes'
    carpeta.mkdir(parents=True, exist_ok=True)
    fecha = datetime.now().astimezone()
    texto = fecha.isoformat()+'\n'+resumen(mapa,resultados)+'\n\nMapa original\n'+mapa.texto()
    for r in resultados:
        texto += f'\n\n{r.nombre}\nExploración: {r.explorados}\nRuta final: {r.camino}\n'+mapa.texto(r.camino,r.explorados)
    ruta = carpeta/f'laberinto_{fecha:%Y%m%d_%H%M%S_%f}.txt'
    ruta.write_text(texto, encoding='utf-8')
    return ruta
