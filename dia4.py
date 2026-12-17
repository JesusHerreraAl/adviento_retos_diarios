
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

def contador_secuencia(ruta: Path):
    """
    rgbrgbrgbr
    ?rv
    o??v???y
    ??bg?v??
    ??b?????
    ???
    """
    combinacion = "" 
    conteo_letras = 0
    #dic_lista = [] 
    with open (ruta, "r", encoding="utf-8") as f:
        texto = f.read().strip().splitlines()
    for linea in texto:
        if linea !="": #tenemos algo en la linea
            letras_linea = len(linea) #tengo el tamaño de cada linea
            for tamanno in range(1, letras_linea + 1):
                """TAMANNO VALE 1 AL PRINCIPIO RECORRE 
                LA LONGITUD DE LETRAS_LINEA  +1, PORQUE ASI LO RECORRE HASTA UNA POSICION MAS (Y ESA NO CUENTA)"""
                #se usara para crear dependiendo del tamaño de cada linea todo con ?
                dic_lista = ["?"] * tamanno #dependiendo de cada tamaño actual crea [?][?]
                posicion=0
                es_valido = True
                for letra in linea:
                    if letra!="?":
                        if dic_lista[posicion]=="?":
                            #si en la posicion en la que estamos hay una interrogacion guardamos ese color
                            dic_lista[posicion] = letra
                        elif dic_lista[posicion] != letra:
                            es_valido=False
                    posicion+=1 #PASAMOS A LA SIGUIENTE POSICION
                    if posicion == tamanno:
                        #si ya alcance el limite de las posiciones al tammano que va recorriendo el bucle
                        posicion =0
                if es_valido:
                    """ES VALIDO LO QUE HACE ES EVALUAR QUE TENGA UNA LETRA"""
                    conteo_letras
                    #si es valido es true sumanos al conteo el tammano de cada linea
                    conteo_letras+=tamanno
                    break
    print(conteo_letras)

#parte temporal para realizar ele ejercicio
"""base = Path(__file__).resolve().parent
ruta= base / "probando.txt"
contador_secuencia(ruta)"""

if __name__ == "__main__":
    ruta_archivo=argumentos()
    contador_secuencia(ruta_archivo)