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


"""
Recorrer la cadena letra por letra.
Para cada letra, buscar su posición en el mapa fijo.
Calcular cuántos pasos hay desde donde estaba el robot hasta ese color.
Sumar esos pasos al total y dejar al robot en ese color.
"""
def buscador_letras(ruta_archivo: Path):
    orden_lista = ["r", "o", "y", "g", "b", "v"]
    linea_a_recorrer = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"
    posicion = 0  # empiezas en rojo
    pasos_totales = 0
    with open(ruta_archivo, "r", encoding="utf-8") as f:
        linea_a_recorrer=f.read().strip()

    for letra in linea_a_recorrer: #for letra in linea_a_recorrer:
        """RECORRO LETRA POR LETRA QUE TENGO QUE BUSCAR, POR ESO INTERNAMENTE HACEMOS TODO PARA BUSCARLA"""
        for paso in range(6): #lo recorro el bucle 6 veces (maximo las posiciones de la lista orden_lista)
            posicion +=1 #en cada pasada sumo uno en la posicion
            pasos_totales +=1 #sumos esos pasos totales
            if posicion == 6: #si llegas a las posicion 6 vuelvo a mi orden_lista  ala posicion0 (tengo que seguir ocn la siguiente letra)
                #si estamos en la posicion 6 tenemos que regresas a la orden_lista a la posicion 0
                posicion=0
            if orden_lista[posicion] == letra:
                #si encontre esa letra de mi lista
                break
    print(pasos_totales)

if __name__ == "__main__":
    ruta_archivo=argumentos()
    buscador_letras(ruta_archivo)