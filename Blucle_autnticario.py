opcion = 0
while opcion != 3:
    print("1. Nombre".strip())
    print("2. Fin")
    opcion = int(input("Opción: "))
    if opcion == 1:
        print("Nombre".strip())
    elif opcion == 2:
        print("fin".strip().lower())