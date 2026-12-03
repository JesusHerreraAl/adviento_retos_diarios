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


def probando(ruta: Path):
    valores_repetidos = {}
    
    with open (ruta, "r", encoding="utf-8") as f:
        for fila in f:
            numero_final = int(fila.strip()) #tengo el numero
            valores_repetidos[numero_final]=valores_repetidos.get(numero_final, 0) + 1
            #print(numero_final)
        ordenados = sorted(valores_repetidos.items(), key=lambda item: item[1], reverse=False)
        #print(ordenados)
        contador = 0
        numero_final=1
        for clave, valor in ordenados[:3]: #recorrera solo las 3 primeras posiciones contando desde el 0 hasta el 2
            #print(clave)
            numero_final*=clave   
    print(numero_final)  

# ESTA PARTE YA NO UTILIZARIA, QUE ES LA QUE USABAMOS PASANDOLE LA RUTA DIRECTA 
# base= Path(__file__).resolve().parent
# ruta_archivo = base / "input.txt"

# probando(ruta_archivo)   

if __name__ == "__main__":
    ruta_archivo=argumentos()
    probando(ruta_archivo)