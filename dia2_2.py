from pathlib import Path
import sys


def argumentos() -> Path:
    """METODO QUE USAMOS PARA VERIFICAR QUE EL COMANDO TIENE 2 ARGUMENTOS"""
    # Lo primero que comprobamos es que se pase un argumento
    if len(sys.argv) != 2:
        print("No pasaste la ruta del input")
        sys.exit(1)

    ruta = Path(sys.argv[1])

    #cOMPROBAMOS QUE LA RUTA SEA UN FICHERO
    if not ruta.is_file():
        print("Debes pasar la ruta de un archivo valido")
        sys.exit(1)

    # Comprobacion que el archivo no esta vacio
    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read().strip()

    if contenido == "":
        print("El archivo input esta vacio")
        sys.exit(1)

    return ruta #retorno la ruta del archivo


def calcular_distancia(ruta: Path):

    # Leo todo el archivo y quito espacios y saltos de llinea
    with open(ruta, "r", encoding="utf-8") as f:
        programa = f.read().strip()


    # Conviero el texto en una lista de letras  suelas "rob" -> ['r', 'o', 'b'].
    # Cada vez que usemos una letra, la sacaremos de esta lista.
    bolsa_letras = list(programa)

    # En nuestras posiciones valdria: r=0, o=1, y=2, g=3, b=4, v=5.
    colores = ["r", "o", "y", "g", "b", "v"]


    # posicion en qué color esta el robot ahora (empieza en 0 que seria la r).
    # total_pasos la distancia acumulada que lleva recorrida.
    posicion = 0
    total_pasos = 0

    # Hay tantos turnos como letras en el programa. En cada turno
    # se elige una letra de la bolsa y se da un paso. 
    # programa es la linea que recorremos letra por letra, y las letras depende de cada texto, como tiene que 
    # ur letra por letra hacemos eso
    for turno in range(len(programa)):


        # Un paso de 6 lleva al mismo color, uno de 5 al anterior, etc.
        # Probamos primero los pasos grandes porque queremos el mayor posible.
        for pasos in [6, 5, 4, 3, 2, 1]:

            # Calculamos a qué posición llegaríamos con ese paso.
            nueva_posicion = posicion + pasos

            # Si la suma es 6 o más, damos la vuelta al círculo restando 6.
            # Ejemplo: desde la v (5) con 2 pasos -> 7 -> 1 (naranja).
            if nueva_posicion >= 6:
                nueva_posicion = nueva_posicion - 6

            # se mira que posicion en que color hay
            color_buscado = colores[nueva_posicion]

            # si hay letras todabia.. se hace
            # Si el color esta en la bolsa, lo usamos. Como estamos probando
            # de mayor a menor, este es el paso más largo disponible.

            if color_buscado in bolsa_letras:
                posicion = nueva_posicion          # nos movemos a ese color
                total_pasos = total_pasos + pasos  # sumamos la distancia
                bolsa_letras.remove(color_buscado) # gastamos esa letra
                break  # ya elegimos para este turno, pasamos al siguiente
            
    # Al terminar todos los turnos, mostramos la distancia total.
    print(total_pasos)


if __name__ == "__main__":
    ruta = argumentos()
    calcular_distancia(ruta)