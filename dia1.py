from pathlib import Path
import sys

def leer_archivo_desde_args():

    if len(sys.argv) != 2:
        print(f"No existe")
        sys.exit(1)

    ruta_archivo = Path(sys.argv[1])

    # 2. Comprobar que el archivo existe y es un archivo válido (no una carpeta)
    if ruta_archivo.exists():


base= Path(__file__).resolve().parent
ruta_archivo = base / "input.txt"


def probando(ruta: Path):
    valores_repetidos = {}
    
    with open (ruta, "r", encoding="utf-8") as f:
        for fila in f:
            numero_final = int(fila.strip()) #tengo el numero
            valores_repetidos[numero_final]=valores_repetidos.get(numero_final, 0) + 1
            #print(numero_final)
        ordenados = sorted(valores_repetidos.items(), key=lambda item: item[1], reverse=True)
        print(ordenados)
        contador = 0
        numero_final=1
        for clave, valor in ordenados[:3]: #recorrera solo las 3 primeras posiciones contando desde el 0 hasta el 2
            print(clave)
            numero_final*=clave   
    print(numero_final)       

probando(ruta_archivo)   