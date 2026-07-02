def mostrar_menu():
    print("\n========== MENU PRINCIPAL ==========")
    print("1. Agregar producto")
    print("2. Buscar producto")
    print("3. Eliminar producto")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar producto")
    print("6. Salir")
    print("=======================================")

def leer_opcion():
    try:
        opcion = int(input("seleccione una opcion (1 - 6): "))
        return opcion
    except ValueError:
        return -1
    
def validar_nombre(nombre):
    if nombre.strip() !="":
        return True
    
def validar_stock(stock_str):
    try:
        valor = int(stock_str)
        if valor >= 0:
                        return True
        return False
    except ValueError:
        return False
    
def validar_precio(precio_str):
    try:
        valor = float(precio_str)
        if valor > 0:
            return True
        return False
    except ValueError:
        return False
    
def agregar_producto(lista_productos):
    print("\n--- AGREGAR PRODUCTO ---")
    nombre = input("Ingrese nombre del producto: ")
    stock_input = input("Ingrese stock del producto: ")
    precio_input = input("Ingrese precio del producto: ")
    if not validar_nombre(nombre):
        print("¡Error! El nombre no puede estar vacío ni ser solo espacios en blanco.")
        return

    if not validar_stock(stock_input):
        print("¡Error! El stock debe ser un número entero mayor o igual que cero.")
        return

    if not validar_precio(precio_input):
        print("¡Error! El precio debe ser un número decimal mayor que cero.")
        return
    nuevo_producto = {
        "nombre": nombre,
        "stock": int(stock_input),
        "precio": float(precio_input),
        "disponible": False
    }
    lista_productos.append(nuevo_producto)
    print(f"¡Producto '{nombre}' registrado con éxito!")

def buscar_producto(lista_productos, nombre_buscar):
    for i in range(len(lista_productos)):
        if lista_productos[i]["nombre"] == nombre_buscar:
            return i
    return -1

def eliminar_producto(lista_productos):
    print("\n--- ELIMINAR PRODUCTO ---")
    nombre_eliminar = input("Ingrese el nombre del producto que desea eliminar: ")
   
    posicion = buscar_producto(lista_productos, nombre_eliminar)
   
    if posicion != -1:
        lista_productos.pop(posicion)
        print(f"¡Producto '{nombre_eliminar}' eliminado con éxito!")
    else:
        print(f"El producto '{nombre_eliminar}' no se encuentra registrado.")

def actualizar_disponibilidad(lista_productos):
    for producto in lista_productos:
        if producto["stock"] > 0:
            producto["disponible"] = True
        else:
            producto["disponible"] = False

def actualizar_disponibilidad(lista_productos):
    for producto in lista_productos:
        if producto["stock"] > 0:
            producto["disponible"] = True
        else:
            producto["disponible"] = False

def mostrar_productos(lista_productos):
    actualizar_disponibilidad(lista_productos)
   
    print("\n=== LISTA DE PRODUCTOS ===")
    if len(lista_productos) == 0:
        print("No hay productos registrados en el sistema.")
        return

    for producto in lista_productos:
        print(f"Nombre: {producto['nombre']}")
        print(f"Stock: {producto['stock']}")
        print(f"Precio: {producto['precio']}")
       
        if producto["disponible"]:
            print("Estado: DISPONIBLE")
        else:
            print("Estado: SIN STOCK")
        print("****************************************")

productos = []

while True:
    mostrar_menu()
    opcion_elegida = leer_opcion()

    match opcion_elegida:
        case 1:
            agregar_producto(productos)
           
        case 2:
            print("\n--- BUSCAR PRODUCTO ---")
            nombre_b = input("Ingrese el nombre del producto a buscar: ")
            pos = buscar_producto(productos, nombre_b)
           
            if pos != -1:
                prod = productos[pos]
                print(f"\n[Encontrado en posición {pos}]")
                print(f"Nombre: {prod['nombre']} | Stock: {prod['stock']} | Precio: ${prod['precio']}")
            else:
                print("¡Error! Producto no encontrado.")
               
        case 3:
            eliminar_producto(productos)
           
        case 4:
            actualizar_disponibilidad(productos)
            print("\n¡Disponibilidad de toda la bodega actualizada correctamente!")
           
        case 5:
            mostrar_productos(productos)
           
        case 6:
            print('\n"Gracias por usar el sistema. Vuelva Pronto"')
            break
           
        case _:
            print("¡Error! Opción inválida. Intente nuevamente.")