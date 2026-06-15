# =====================================
# AALG - T3
# Laberinto con Backtracking
# Alumno: Harold Fabian Jimenez Coronel
# Código: N00369887
# =====================================

laberinto = [
    ["F", 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    ["I", 1, -1, 1, 1, 1, 0, 1, 1]
]

N = 9

solucion = [[0 for _ in range(N)] for _ in range(N)]
visitado = [[False for _ in range(N)] for _ in range(N)]
camino = []


def mostrar_laberinto():
    print("\nLABERINTO ORIGINAL:\n")

    for fila in laberinto:
        for celda in fila:
            print(f"{str(celda):>3}", end="")
        print()


def mostrar_solucion():
    print("\nMATRIZ SOLUCION:\n")

    for fila in solucion:
        for celda in fila:
            print(f"{celda:>3}", end="")
        print()


def mostrar_camino():
    print("\nRECORRIDO FINAL:\n")

    for i, posicion in enumerate(camino, start=1):
        print(f"Paso {i}: {posicion}")


def obtener_costo(celda):
    if celda == -1:
        return 1
    elif celda == -2:
        return 2
    return 0


def backtracking(fila, columna, vidas):

    # Fuera de límites
    if fila < 0 or fila >= N or columna < 0 or columna >= N:
        return False

    # Ya visitada
    if visitado[fila][columna]:
        return False

    # Celda bloqueada
    if laberinto[fila][columna] == 0:
        return False

    vidas_restantes = vidas - obtener_costo(laberinto[fila][columna])

    # Sin vidas
    if vidas_restantes <= 0:
        return False

    visitado[fila][columna] = True
    solucion[fila][columna] = 1
    camino.append((fila, columna))

    # Llegó a la meta (F)
    if fila == 0 and columna == 0:
        return True

    # Orden de movimiento:
    # abajo, derecha, arriba, izquierda
    movimientos = [
        (1, 0),
        (0, 1),
        (-1, 0),
        (0, -1)
    ]

    for df, dc in movimientos:

        nueva_fila = fila + df
        nueva_columna = columna + dc

        if backtracking(
            nueva_fila,
            nueva_columna,
            vidas_restantes
        ):
            return True

    # Backtracking
    solucion[fila][columna] = 0
    camino.pop()
    visitado[fila][columna] = False

    return False


def main():

    mostrar_laberinto()

    print("\nBuscando salida...\n")

    if backtracking(8, 0, 3):

        print("EL RATON ENCONTRO LA SALIDA")

        print(f"\nCantidad de pasos: {len(camino)}")

        mostrar_camino()

        mostrar_solucion()

    else:

        print("NO EXISTE CAMINO VALIDO")


if __name__ == "__main__":
    main()