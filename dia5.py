from pathlib import Path
import sys


def argumentos() -> Path:
    if len(sys.argv) != 2:
        print("Indica la ruta del archivo")
        sys.exit(1)

    ruta = Path(sys.argv[1])

    if not ruta.is_file():
        print("Tienes que pasar la ruta de un archivo válido")
        sys.exit(1)

    with open(ruta, "r", encoding="utf-8") as f:
        contenido = f.read().strip()

    if contenido == "":
        print("El archivo input está vacío")
        sys.exit(1)

    return ruta


def pulsar_boton(numero_actual: int, boton: str) -> int:
    """
    Control de que hace cada boton
    """
    # Le quitamos los corchetes para quedarnos solo con lo de dentro y poder controlar mejor la linea
    texto = boton.replace("[", "").replace("]", "")
    

    if texto == "oct":
        # Pasamos el número a octal y quitamos el "0o" que pone Python delante
        en_octal = oct(numero_actual).replace("0o", "")
        return int(en_octal)

    elif texto == "bksp":
        # Al dividir entre 10 sin decimales borra el ultimo numero
        return numero_actual // 10

    elif "*" in texto:
        # Quitamos el "*" y multiplicamos
        multiplicador = int(texto.replace("*", ""))
        return numero_actual * multiplicador

    elif "/" in texto:
        # Quitamos el "/" y dividimos redondeando hacia abajo
        divisor = int(texto.replace("/", ""))
        return numero_actual // divisor

    elif "->" in texto:
        # Separamos el numero por el nuemo numero parte[0] -> parte[1]
        partes = texto.split("->")
        cambiado = str(numero_actual).replace(partes[0], partes[1])
        return int(cambiado)

    else:
        # Si es un botón normal de número, lo añadimos al final
        if numero_actual == 0:
            return int(texto)
        else:
            return int(str(numero_actual) + texto)


def calcular_suma_microondas(ruta: Path):
    """
    Leemos el archivo lo limpiamos y spliteams la linea
    """
    with open(ruta, "r", encoding="utf-8") as f:
        lista_botones = f.read().strip().split()

    #hacemos una lista que tendremos todos los numeros obtenidos
    numeros_obtenidos = [0]

   
    #lAS PULSACIONES MAXIMAS DE BOTON SON 3, POR LO TANTO HACEMOS 3 BUCLES PARA CADA BOTON, BUSCANDO
    #EL RESULTADO Y AGREGANDOLO A LA LISTA, ASI LUEGO DE HACER LAS 3 PULSACIONES SUMAMOS ESOS VALORES DE ESA LISTA
    #PARA OBTENER EL RESULTADO. 
    for boton1 in lista_botones:
        #boton 1 hara varias pulsaciones
        #print(f"Bucle 1 Se pulso = > {boton1}")
        resultado1 = pulsar_boton(0, boton1)
        #sai el resultado 1 no estan el la lista de numeros obtenidos lo agrega, no agrega repetidos
        if resultado1 not in numeros_obtenidos:
            numeros_obtenidos.append(resultado1)

        for boton2 in lista_botones:
            #print(f"Bucle 2 Se pulso = > {boton2}")
            resultado2 = pulsar_boton(resultado1, boton2)
            if resultado2 not in numeros_obtenidos:
                numeros_obtenidos.append(resultado2)

            for boton3 in lista_botones:
                #print(f"Bucle 3 Se pulso = > {boton3}")
                resultado3 = pulsar_boton(resultado2, boton3)
                if resultado3 not in numeros_obtenidos:
                    numeros_obtenidos.append(resultado3)

    """
    Se suma todo
    """
    suma_total = 0
    #LOS VALORES ESTAN EN NUMEROS OBTENIDOS QUE LOS IRA SUMANDO
    print(f"La lista tiene: {len(numeros_obtenidos)}")
    for numero in numeros_obtenidos:
        
        suma_total+=numero

    print(suma_total)


if __name__ == "__main__":
    ruta = argumentos()
    calcular_suma_microondas(ruta)