import sys
from pathlib import Path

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

def contador_luz(ruta: Path) ->dict [int, set[int]]:
    """CONTADOR DE LUZ, PRIMER VALOR EL ID 
    SEGUIDO POR LOS DESTINOS A LOS QUE ESTA CONECTADOS"""
    luz : dict[int, set[int]] = {} #almacenare aqui 
    """
        7-8
        6-9,8
        1-4,6
        5-7,6,2
        9-2,4
        3-1
        8-3
    """
    with open (ruta, "r", encoding="utf-8")as f:
        for linea in f:
            #origen solo tiene un valor y destinos los restantes (linea ej: 7,6,2)
            origen, destinos = linea.strip().split("-")
            #print(origen) muestra los id
            #print(destinos) mmuestra los destinos
            origen = int(origen) #casteamos el origen
            for destino in destinos.split(","):
                #print(destino) valor individual de cada linea spliteada por , cada paso es un numero
                destino = int(destino) #pasamos a entero
                """SETFEDAULT lo que hace es que si la clave existe nos devuelve el valor que tiene
                si no existe, crea esa clave con el valor que se le pase.
                En este caso hace su clave origen y añade el destino
                pero tambien crea la clave de ese destino con valor de su origen 
                ya que los valos son cruzados tambien"""
                luz.setdefault(origen, set()).add(destino)
                luz.setdefault(destino, set()).add(origen)

    return luz

def dividir_capas(luz: dict[int, set[int]]):
    """COMO EL CUADRADO ES IGUAL EN TODOS LOS LADOS, QUITAMOS
        CADA LINEA EXTERIOR HASTA QUEDARNOS CON UN SOLO VALOR, EL CUAL ES EL CENTRO"""
    vivas = list(luz.keys()) #OBTENEMOS LA CLAVE DEL DICCIOARIO

    while len(vivas) > 1:
        #nos aseguramos que sigamos hasta quedarnos con esa longitud en 1
        borde = []

        #Recorremos cada luz que sigue viva y contamos sus vecinos vivos
        for n in vivas:
            #en algun caso no tengamos el borde significa que el cuadrado 
            # tiene lineas pares por lo tantos no hay centro
            vecinos_vivos = 0
            for vecino in luz[n]:
                if vecino in vivas:
                    vecinos_vivos = vecinos_vivos + 1

            # Si tiene menos de 4 vecinos vivos, está en el borde exterior
            if vecinos_vivos < 4:
                borde.append(n)

        # Quitamos todas las luces del borde de la lista de vivas
        for n in borde:
            vivas.remove(n)
            
    #Cuando solo queda una luz, esa es la del centro
    print(vivas[0]) #imprmimios posicion 0 que es la que queda

if __name__ == "__main__":
    ruta_archivo=argumentos()
    dividir_capas(contador_luz(ruta_archivo))