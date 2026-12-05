# Curso: Fundamentos de Programación (213022)
# Samuel esteban carrabza rincon 
# Fase 5 - Evaluación Final POA
# Problema 2: Gestión de promociones en el menú de un restaurante

def calcular_precio_final(categoria, precio_base, categoria_objetivo="Platos Fuertes", umbral_precio=25000):
    """
    Calcula el precio final de un producto del menú aplicando un 15% de descuento
    si pertenece a la categoría objetivo y su precio base supera el umbral establecido.
    """
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        descuento = precio_base * 0.15
        return precio_base - descuento
    return precio_base


def generar_reporte_menu(matriz_menu, categoria_objetivo="Platos Fuertes", umbral_precio=25000):
    """
    Recorre la matriz del menú y muestra en consola el nombre del producto,
    su precio base y el precio final luego de aplicar la promoción si corresponde.
    """
    print("=" * 72)
    print("REPORTE DE PROMOCIONES DEL MENÚ DEL RESTAURANTE")
    print(f"Condición: 15% de descuento en '{categoria_objetivo}' con precio > ${umbral_precio:,.0f}")
    print("=" * 72)
    print(f"{'Producto':<28} | {'Categoría':<16} | {'Precio Base':>11} | {'Precio Final':>12}")
    print("-" * 72)

    for fila in matriz_menu:
        nombre_producto = fila[0]
        categoria = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(categoria, precio_base, categoria_objetivo, umbral_precio)
        print(f"{nombre_producto:<28} | {categoria:<16} | ${precio_base:>10,.0f} | ${precio_final:>11,.0f}")

    print("=" * 72)


if __name__ == "__main__":
    # Matriz con 6 productos de diferentes categorías: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja Paisa", "Platos Fuertes", 32000],
        ["Jugo Natural en Agua", "Bebidas", 6000],
        ["Churrasco a la Parrilla", "Platos Fuertes", 45000],
        ["Limonada de Coco", "Bebidas", 12000],
        ["Postre de Natas", "Postres", 9500],
        ["Ajiaco Santafereño", "Platos Fuertes", 24000]
    ]

    generar_reporte_menu(menu_restaurante)