from pathlib import Path
import sys


def argumentos() -> Path:
    if len(sys.argv) != 2:
        print("Indica la ruta del archivo.")
        sys.exit(1)

    ruta = Path(sys.argv[1])

    if not ruta.is_file():
        print("Tienes que pasar la ruta de un archivo válido.")
        sys.exit(1)

    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read().strip()

    if contenido == "":
        print("El archivo input está vacío.")
        sys.exit(1)

    return ruta


def contar_cuadrados_rotados(ruta: Path):
    with open(ruta, "r", encoding="utf-8") as f:
        mapa = f.read().strip().splitlines()

    alto = len(mapa)
    ancho = len(mapa[0])
    total_cuadrados = 0

    for fila in range(alto):
        for columna in range(ancho):

            if mapa[fila][columna] == "#":
                for pasos_derecha in range(1, ancho):
                    for pasos_abajo in range(0, alto):

                        fila_derecha = fila + pasos_abajo
                        columna_derecha = columna + pasos_derecha

                        fila_izquierda = fila + pasos_derecha
                        columna_izquierda = columna - pasos_abajo

                        fila_abajo = fila + pasos_abajo + pasos_derecha
                        columna_abajo = columna + pasos_derecha - pasos_abajo

                        if fila_abajo < alto and columna_derecha < ancho and columna_izquierda >= 0:
                            esquina_derecha = mapa[fila_derecha][columna_derecha]
                            esquina_izquierda = mapa[fila_izquierda][columna_izquierda]
                            esquina_abajo = mapa[fila_abajo][columna_abajo]

                            if esquina_derecha == "#" and esquina_izquierda == "#" and esquina_abajo == "#":
                                total_cuadrados = total_cuadrados + 1

    print(total_cuadrados)


if __name__ == "__main__":
    ruta = argumentos()
    contar_cuadrados_rotados(ruta)