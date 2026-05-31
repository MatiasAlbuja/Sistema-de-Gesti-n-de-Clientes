import csv

clientes = []
errores = []

# Cargar clientes desde el archivo CSV
def cargar_csv():
    try:
        with open("clientes.csv", "r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)

            for linea, fila in enumerate(lector, start=2):
                try:
                    # Validar campos obligatorios
                    if (fila["id"] == "" or
                        fila["nombre"] == "" or
                        fila["email"] == "" or
                        fila["ciudad"] == "" or
                        fila["edad"] == ""):

                        raise ValueError("Campo vacío")

                    cliente = {
                        "id": int(fila["id"]),
                        "nombre": fila["nombre"],
                        "email": fila["email"],
                        "ciudad": fila["ciudad"],
                        "edad": int(fila["edad"])
                    }

                    clientes.append(cliente)

                except:
                    errores.append(linea)

        print("\n=== CARGA FINALIZADA ===")
        print("Clientes válidos:", len(clientes))
        print("Registros inválidos:", len(errores))

    except FileNotFoundError:
        print("No se encontró el archivo clientes.csv")


# Buscar cliente por ID
def buscar_por_id():
    try:
        id_buscar = int(input("Ingrese el ID: "))

        for cliente in clientes:
            if cliente["id"] == id_buscar:
                print("\nCliente encontrado:")
                print(cliente)
                return

        print("Cliente no encontrado.")

    except ValueError:
        print("Debe ingresar un número.")


# Listar clientes por ciudad
def buscar_por_ciudad():
    ciudad = input("Ingrese la ciudad: ").strip()

    encontrados = False

    print("\nClientes encontrados:\n")

    for cliente in clientes:
        if cliente["ciudad"].lower() == ciudad.lower():
            print(cliente)
            encontrados = True

    if not encontrados:
        print("No existen clientes en esa ciudad.")


# Listar clientes ordenados por edad
def listar_por_edad():
    ordenados = sorted(clientes, key=lambda cliente: cliente["edad"])

    print("\n=== CLIENTES ORDENADOS POR EDAD ===\n")

    for cliente in ordenados:
        print(cliente)


# Mostrar errores
def mostrar_errores():
    print("\nRegistros inválidos:", len(errores))

    if len(errores) > 0:
        print("Líneas con error:")
        for linea in errores:
            print("Línea", linea)


# Menú principal
def menu():

    cargar_csv()

    while True:

        print("\n==============================")
        print(" SISTEMA DE CLIENTES")
        print("==============================")
        print("1. Buscar cliente por ID")
        print("2. Listar clientes por ciudad")
        print("3. Listar clientes por edad")
        print("4. Mostrar errores")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            buscar_por_id()

        elif opcion == "2":
            buscar_por_ciudad()

        elif opcion == "3":
            listar_por_edad()

        elif opcion == "4":
            mostrar_errores()

        elif opcion == "5":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


# Inicio del programa
menu()