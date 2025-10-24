import random

VOC = set("aeiou")

def letra_azar():
    
    return chr(97 + random.randint(0, 25))

def palabra4_azar():
    
    return "".join(letra_azar() for _ in range(4))

def tiene_vocal(pal):
  
    return any(ch in VOC for ch in pal)

# ============
def crear_matriz(filas, columnas):
    
    return [[palabra4_azar() for _ in range(columnas)] for _ in range(filas)]

def imprimir_matriz(M):
    print("\nMatriz generada:")
    for fila in M:
        print(" ".join(fila))


def contar_vocales_DyV(M, r0, r1, c0, c1):
    """
    Divide y Vencerás para contar cuántas palabras tienen al menos una vocal.
    Trabaja en el rango de filas [r0, r1) y columnas [c0, c1).
    """
    alto = r1 - r0
    ancho = c1 - c0

    if alto == 1 and ancho == 1:
        return 1 if tiene_vocal(M[r0][c0]) else 0

    if alto == 1:
        midc = c0 + ancho // 2
        return (contar_vocales_DyV(M, r0, r1, c0, midc) +
                contar_vocales_DyV(M, r0, r1, midc, c1))

    if ancho == 1:
        midr = r0 + alto // 2
        return (contar_vocales_DyV(M, r0, midr, c0, c1) +
                contar_vocales_DyV(M, midr, r1, c0, c1))

   
    midr = r0 + alto // 2
    midc = c0 + ancho // 2

    return (
        contar_vocales_DyV(M, r0,  midr, c0,  midc) +
        contar_vocales_DyV(M, r0,  midr, midc, c1) +
        contar_vocales_DyV(M, midr, r1,  c0,  midc) +
        contar_vocales_DyV(M, midr, r1,  midc, c1)
    )

# ===== MOSTRAR======
if __name__ == "__main__":
    try:
        filas = int(input("Ingrese cantidad de filas: "))
        columnas = int(input("Ingrese cantidad de columnas: "))
    except:
        print(" Entrada inválida. Debe ingresar números enteros.")
        raise SystemExit

    M = crear_matriz(filas, columnas)
    imprimir_matriz(M)

    total = contar_vocales_DyV(M, 0, filas, 0, columnas)
    print(f"\n Total de palabras con al menos una vocal: {total} de {filas*columnas}")