from pathlib import Path
import sys

def contador_cuadrados(ruta):

    with open (ruta,  "r", encoding="utf-8") as f:
        mapa = f.read().strip().splitlines()
        
    
    alto = len(mapa) #ALTO ES CUANTAS LINEAS TIENE
    ancho = len(mapa[0]) #CUANTAS COLUMNAS TIENE CADA LINEA
    contador_cuadrados= 0 #CONTADOR DE LOS CUADRADOS (ARBOLES)

    for fila in range(alto):
        for columna in range(ancho):
            if mapa[fila][columna]== "#":
                for lado in range(1, ancho):
                    if fila + lado < alto and columna + lado < ancho:
                        #antes de poder seguir comporbamos que en la fila en la que estamos mas el lado no supere el alto del mapa
                        #y comprobamos que en la clumna en la que estamos + el lado  no supera el ancho, ya que si hace estas dos condiciones es que no nos hemos 
                        #salido de los bordes.
                        arriba_derecha= mapa[fila][columna+lado]
                        abajo_izquierda = mapa[fila + lado][columna]
                        abajo_derecha = mapa[fila + lado][columna + lado]
                        #asignamos cada posible valor en las esquinas y luego comprobamos que esas esquinas tengan arbol #
                        if arriba_derecha == "#" and abajo_izquierda== "#" and abajo_derecha=="#":
                            contador_cuadrados+=1 #si tiene sumamos uno
    print(contador_cuadrados)
    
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

if __name__ == "__main__":
    ruta_archivo=argumentos()
    contador_cuadrados(ruta_archivo)