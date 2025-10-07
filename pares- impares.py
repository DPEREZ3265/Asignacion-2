# datos_2021_analysis.py

# Datos corregidos (corregido el error de coma entre 3 y 4)
datos_2021 = [1, 2, 3, 4, 5, 6, 7, 100, 91, 110, 900, 21, 33, 32, 2, 4, 8, 10, 13, 13, 16, 15, 1302]

# Separar pares e impares
pares = [x for x in datos_2021 if x % 2 == 0]
impares = [x for x in datos_2021 if x % 2 != 0]

# Detectar valores atípicos usando el método del IQR
def encontrar_outliers(lista):
    lista_ordenada = sorted(lista)
    n = len(lista_ordenada)

    # Calcular Q1 y Q3
    def obtener_cuartil(lista, q):
        pos = (len(lista) + 1) * q
        if pos.is_integer():
            return lista[int(pos) - 1]
        else:
            menor = int(pos) - 1
            mayor = menor + 1
            return (lista[menor] + lista[mayor]) / 2

    Q1 = obtener_cuartil(lista_ordenada, 0.25)
    Q3 = obtener_cuartil(lista_ordenada, 0.75)
    IQR = Q3 - Q1

    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR

    outliers = [x for x in lista if x < limite_inferior or x > limite_superior]
    return outliers

# Calcular outliers
outliers = encontrar_outliers(datos_2021)

# Resultados
print("Números pares:", pares)
print("Números impares:", impares)
print("Valores atípicos (outliers):", outliers)
