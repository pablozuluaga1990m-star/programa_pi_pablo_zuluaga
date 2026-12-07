# ======================================================
# FASE 5 - EVALUACIÓN FINAL POA
# Problema 2: Gestión de promociones en un restaurante
# ======================================================

# Función para calcular el precio final de un producto
def calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral):
    """
    Aplica un descuento del 15% si:
    1. El producto pertenece a la categoría objetivo.
    2. El precio base es mayor al umbral establecido.
    """

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * 0.85  # Descuento del 15%
    else:
        precio_final = precio_base

    return precio_final


# ------------------------------------------------------
# Matriz de productos
# Formato:
# [Nombre del producto, Categoría, Precio base]
# ------------------------------------------------------

productos = [
    ["Hamburguesa", "Comida Rápida", 25000],
    ["Pizza", "Comida Rápida", 35000],
    ["Ensalada", "Saludable", 18000],
    ["Jugo Natural", "Bebidas", 12000],
    ["Lasaña", "Comida Italiana", 32000],
    ["Pasta Alfredo", "Comida Italiana", 40000]
]

# ------------------------------------------------------
# Parámetros de la promoción
# ------------------------------------------------------

categoria_objetivo = "Comida Italiana"
umbral = 30000

# ------------------------------------------------------
# Encabezado de salida
# ------------------------------------------------------

print("\n" + "=" * 70)
print("PROMOCIÓN DEL RESTAURANTE")
print("=" * 70)

print(
    f"{'Producto':<20}"
    f"{'Categoría':<20}"
    f"{'Precio Base':<15}"
    f"{'Precio Final'}"
)

print("-" * 70)

# ------------------------------------------------------
# Recorrer la matriz y aplicar la promoción
# ------------------------------------------------------

for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(
        categoria,
        precio_base,
        categoria_objetivo,
        umbral
    )

    print(
        f"{nombre:<20}"
        f"{categoria:<20}"
        f"${precio_base:<14,.0f}"
        f"${precio_final:,.0f}"
    )

print("-" * 70)
print("Fin del programa.")
