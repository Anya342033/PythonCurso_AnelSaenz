productos = [
    {"nombre": "Taza", "precio": 150, "disponible": True},
    {"nombre": "Plato", "precio": 100, "disponible": True},
    {"nombre": "Vaso", "precio": 50, "disponible": False},
    {"nombre": "Cubiertos", "precio": 115, "disponible": False},    
]

# 1. Imprimir solo los productos disponibles
print("Productos disponibles:")
for producto in productos:
    if producto["disponible"]:
        print(f"- {producto['nombre']}: (${producto['precio']})")

# 2. Observar los productos no disponibles
print("\nProductos no disponibles:")
for producto in productos:
    if not producto["disponible"]:
        print(f"- {producto['nombre']}: (no disponible)")

# 3. Costo de 2 unidades del primer producto de la lista
primer_producto = productos[0]
costo_dos_unidades = primer_producto["precio"] * 2
print(f"\nCosto de 2 unidades de {primer_producto['nombre']}: ${costo_dos_unidades}")
