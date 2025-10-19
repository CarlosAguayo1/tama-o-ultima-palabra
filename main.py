def longitud_ultima_palabra(oracion: str) -> int:

    palabras =oracion.strip().lower().split()

    if not palabras:
        return 0

    ultima = palabras[-1]
    return len(ultima)

consola = input("Escribe una horacion: ")

tamaño = longitud_ultima_palabra(consola)

if tamaño == 0:
    print("no escribiste ninguna palabra")

else:
    print(f"el numero de letras de la ultima palabra es: {tamaño}")