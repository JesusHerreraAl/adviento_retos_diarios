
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
    combinacion = ""
    with open (ruta, "r", encoding="utf-8") as f:
        for linea in f:
            if linea !="": #tenemos algo en la linea
                for letra in linea:
                    if letra!="?":
                        combinacion+=letra
                    print (letra)
                    
            
            
    pass

#parte temporal para realizar ele ejercicio
base = Path(__file__).resolve().parent
ruta= base / "probando.txt"
contador_secuencia(ruta)

if __name__ == "__main__":
    ruta_archivo=argumentos()
    contador_secuencia(ruta_archivo)