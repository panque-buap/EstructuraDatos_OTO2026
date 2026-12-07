# Robot explorador — propuesta A
Simulador didáctico en Python, preparado con asistencia de IA para revisión y adaptación del equipo. No representa un robot físico.

## Ejecutar (Python 3.10+)
Desde esta carpeta:
- `python3 main.py --gui` abre la interfaz (requiere Tkinter, comprobar con `python3 -m tkinter`).
- `python3 main.py` abre la consola.
- `python3 main.py --filas 20 --columnas 24 --semilla 42` reproduce el caso del reporte.
- `python3 -m unittest discover -s tests -v` ejecuta las pruebas.

Generar crea la matriz; Comparar guarda un TXT en reportes/ y clasifica BFS, DFS iterativo, DFS recursivo, Greedy y A*. Selecciona una fila y pulsa Animar exploración para ver el orden de celdas expandidas (no es un movimiento físico continuo del robot). Las rutas finales sí son continuas y válidas. La dificultad controla la apertura de muros adicionales; no es un porcentaje exacto de paredes ni garantiza un aumento monotónico de longitud.

Los datos se generan localmente. No requiere paquetes externos para el motor. Los diagramas y evidencias están en docs/. Los tiempos dependen del equipo. La fecha en cada TXT corresponde a la ejecución real del sistema.

## Aportaciones
Completar con los cambios reales de cada integrante y verificar con el docente si acepta las dos propuestas (la consigna pide elegir una). No atribuir el código de referencia generado con IA a una persona sin sus cambios y revisión.
