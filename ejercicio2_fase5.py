# Matriz del menú
menu = [
    ["Hamburguesa", "Comida rápida", 18000],
    ["Pizza", "Comida rápida", 25000],
    ["Ensalada", "Saludable", 14000],
    ["Jugo Natural", "Bebida", 9000],
    ["Pasta", "Italiana", 22000],
    ["Café", "Bebida", 6000]
]

# Categoría y umbral
categoria_objetivo = "Comida rápida"
umbral = 20000


# Función para calcular el precio final
def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral:
        return precio * 0.85
    return precio


# Mostrar resultados
print("MENÚ DEL RESTAURANTE")

for producto in menu:
    nombre, categoria, precio = producto
    precio_final = calcular_precio_final(categoria, precio)

    print(f"Producto: {nombre}")
    print(f"Precio base: ${precio}")
    print(f"Precio final: ${precio_final:.0f}")
    print("-" * 30)