# Agregar la propuesta A al repositorio
Primero confirmar que Rafa acepta incluir ambas propuestas. La consigna oficial pide elegir una.

En el repositorio clonado y actualizado (desde Terminal):

```sh
git status
git switch main
git pull --ff-only
git switch -c robot-laberinto
```

Copia la carpeta Robot_Laberinto descomprimida dentro de la raíz del repositorio. No sobrescribas src/ ni main.py del proyecto original. En la terminal:

```sh
cd Robot_Laberinto
python3 -m unittest discover -s tests -v
python3 main.py --gui
```

Cierra la ventana y vuelve a la raíz. Revisa los archivos y registra los cambios reales:

```sh
cd ..
git add Robot_Laberinto
git diff --cached --stat
git commit -m "Agrega simulador de laberintos y pruebas"
git push -u origin robot-laberinto
```

En GitHub abre un Pull Request hacia main; cada integrante revisa y registra las aportaciones reales que haya hecho. No falsifiques fechas ni autores. Antes de mezclar, confirma que el profesor tenga acceso y que las pruebas pasen.
