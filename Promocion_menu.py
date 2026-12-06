# Nombre del estudiante: Dumar Johan Porras Millán
# Grupo: 213022_1007
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (213022)
# Código Fuente: autoría propia
# Fase 5 - Evaluación Final POA - Problema 2:
# Promoción en el menú de un restaurante
# ---------------------------------------------------------------
# Regla: 15 % de descuento a los productos de la categoría objetivo
# cuyo precio base sea MAYOR al umbral. Si no se cumplen las dos
# condiciones, se mantiene el precio base.
# ---------------------------------------------------------------

# ------------------------------------------------------------------
# Constantes de la promoción
# ------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # categoría que recibe la promoción
UMBRAL_PRECIO = 30000                 # el precio debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 0.15           # 15 % de descuento

# Posición de cada dato dentro de una fila de la matriz
COL_NOMBRE = 0
COL_CATEGORIA = 1
COL_PRECIO = 2

# ------------------------------------------------------------------
# Datos iniciales: matriz del menú (9 productos, 4 categorías)
# ------------------------------------------------------------------
menu = [
    ["Bandeja paisa", "Plato fuerte", 38000],
    ["Ajiaco santafereño", "Plato fuerte", 32000],
    ["Sobrebarriga en salsa", "Plato fuerte", 30000],
    ["Arroz con pollo", "Plato fuerte", 26000],
    ["Picada para dos", "Entrada", 45000],
    ["Empanadas (3 unidades)", "Entrada", 9000],
    ["Limonada de coco", "Bebida", 9500],
    ["Jugo natural en agua", "Bebida", 7000],
    ["Postre de natas", "Postre", 11000],
]


# ------------------------------------------------------------------
# Funciones
# ------------------------------------------------------------------
def aplica_promocion(categoria, precio_base):
    """Devuelve True si el producto cumple las DOS condiciones."""
    categoria_limpia = categoria.strip().lower()
    es_categoria_objetivo = categoria_limpia == CATEGORIA_OBJETIVO.lower()
    supera_umbral = precio_base > UMBRAL_PRECIO
    return es_categoria_objetivo and supera_umbral


def calcular_precio_final(categoria, precio_base):
    """Calcula el precio final, aplicando la promoción si corresponde."""
    if aplica_promocion(categoria, precio_base):
        descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return round(precio_final, 2)


def formato_pesos(valor):
    """Da formato de pesos colombianos a un número: 38000 -> $ 38.000"""
    return "$ " + f"{valor:,.0f}".replace(",", ".")


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el precio base y final de cada producto."""
    linea = "-" * 78
    print(linea)
    print(f"{'Producto':<26}{'Categoría':<15}{'Precio base':>13}"
          f"{'Precio final':>14}{'Promo':>8}")
    print(linea)

    productos_con_promocion = 0
    ahorro_total = 0

    for fila in matriz:
        nombre = fila[COL_NOMBRE]
        categoria = fila[COL_CATEGORIA]
        precio_base = fila[COL_PRECIO]

        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:
            marca = "Sí"
            productos_con_promocion = productos_con_promocion + 1
            ahorro_total = ahorro_total + (precio_base - precio_final)
        else:
            marca = "No"

        print(f"{nombre:<26}{categoria:<15}{formato_pesos(precio_base):>13}"
              f"{formato_pesos(precio_final):>14}{marca:>8}")

    print(linea)
    print("Productos con promoción:", productos_con_promocion,
          "de", len(matriz))
    print("Ahorro total en los productos con promoción:",
          formato_pesos(ahorro_total))


def main():
    print("=" * 78)
    print("RESTAURANTE - APLICACIÓN DE PROMOCIÓN EN EL MENÚ".center(78))
    print("=" * 78)
    print(f"Categoría objetivo : {CATEGORIA_OBJETIVO}")
    print(f"Umbral de precio   : mayor a {formato_pesos(UMBRAL_PRECIO)}")
    print(f"Descuento          : {PORCENTAJE_DESCUENTO * 100:.0f} %")
    print()
    mostrar_informe(menu)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
