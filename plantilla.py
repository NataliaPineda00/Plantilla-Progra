#Plantilla uso general
#MENU

def menu():
    print("=============================")
    print("1. Ingreso de datos:")
    print("2.#")
    print("3.#")
    print("4.#")
    print("5. Salir del sistema")

    while True:
        menu()
        option = int(input("Elige una opción"))

        if option == 1:
            print("=============================")

        if option == 2:
            print("=============================")
            print("")

        if option == 3:
            print("=============================")

        if option == 4:
            print("=============================")

        if option == 5:
            print("=============================")
            print("Saliendo del sistema....")
            print("=============================")
            break

#validaciones con enteros positivos
def validate_positive(mensaje):
    while True:
        try:
            dato1 = int(input(mensaje))
            if dato1 > 0:
                return dato1
            else:
                print("Error: El número debe ser positivo")
        except ValueError:
            print("Error: Debe ingresar un número entero.")

#Ingreso de registros
def inserts():
    print("\n=== NUEVO REGISTRO ===")

    code = validate_positive("Ingresa el código: ")
    name = input("Ingrese el nombre: ")

    registros = {
        "codigo": code,
        "nombre": name
    }

    registros.append(registros)
    print("Registro agregado con exito. ")