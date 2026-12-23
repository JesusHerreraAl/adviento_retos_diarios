import sys
from pathlib import Path

def argumentos() -> Path:
    #diseño profesor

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
def contador_luz(ruta:Path):
    #@ para definir una clase sin definir init, nos sirve para declarar get y set facilmente
    #BUSCAR DOS LADOS QUE TENGAN SOLO 2 CONEXIONES PARA SABER QUE ESQUINA ES
    #LEEMOS CADA LINEA Y HACEMOS SPLIT DE CADA LINEA, A LADO IZQUIERDO NUMERO Y AL LADO DERECHO CONEXIONES, Y SPLIT POR , DE LAS OTRAS CONEXIONES
    #UN DICCIONARIO CON ID : [CONEXION]
    luz = {} #se guardara la luz con sus xonexiones
    with open (ruta, "r", encoding="utf-8") as f:
        for linea in f:
            linea_splited=list(map(int, linea.strip().replace("-", ",").split(","))) #limpiamos, reemplazamos el guion por coma y hacemos todo entero
            #print (f"LINEA: {linea}")
            for n , id in enumerate(linea_splited):
                con = luz.get(id,set())
                if n > 0:
                    luz[id] = con | set((linea_splited[0],))
                else:
                    print(f"CONEXION PREVIA: {con}")
                    con = luz.get(id,set())
                    luz[id] = con | set([x for x in linea_splited if x!=id])
                    #print(f"DESPUES DE LA CONEXION: {luz[id]}")
                    #luz[id]=id.get(numero_final, 0) + 1
    esquinas = list(filter(lambda x : len(x[1])==2, luz.items()))      
    print(esquinas) 
    print(get_lado(luz))
    return luz
    
def get_lado(luz: dict[int, set[int]])-> list[int]:
    esquina, con = list(filter(lambda x : len(x[1])==2, luz.items()))[0] #del primer valor del diccionario 
    lado = [esquina,list(con)[0]] #me quedo con el id
    previo = esquina
    actual = con[0]
    while len(luz[actual]) >2 :
        """mientras en el que estemos sea mayor de 2 para sacar todos los lados"""
        con = luz[actual]
        for c in con:
            if c==previo:
                continue
            elif len(luz[c])<=3:
                previo = actual
                actual = c
                lado.append(c)
                break
        raise ValueError ("NO SE HA ENCONTRADO EL SIGUIENTE")
    return lado


if __name__ == "__main__":
    ruta_archivo=argumentos()
    contador_luz(ruta_archivo)