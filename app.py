carrito = [
    #{"nombre": "pan", "precio": 2000, "cantidad": 2},
    #{"nombre": "leche", "precio": "x", "cantidad": 1},
]

def calcular_total(carrito):
    total = 0

    for item in carrito:
        try:
            total += item["precio"] * item["cantidad"]  
        except (ValueError, TypeError) as e:
            print(f"Error: Valores invalidos ({e})")
            continue

    return total

def agregar_articulo(carrito, nombre, precio, cantidad):
    carrito.append({"nombre": nombre, "precio": precio, "cantidad": cantidad})

while True:
    menu = input("seleccione una opción:\n1. Agregar artículo\n2. Calcular total\n")

    if menu == "1":
        nombre = input("Ingrese el nombre del artículo: ")
        precio = input("Ingrese el precio del artículo: ")
        cantidad = input("Ingrese la cantidad del artículo: ")

        try:
            precio = float(precio)
            cantidad = int(cantidad)
            agregar_articulo(carrito, nombre, precio, cantidad)
        except ValueError:
            print("Error: Precio y cantidad deben ser números.")

    elif menu == "2":
        print(f"Total: {calcular_total(carrito)}")
        break
    
    else:
        print("Ingrese un valor valido.")