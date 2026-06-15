clave="12345"
contraseña= input("ingresa una contraseña:".upper())
if len(contraseña) > 8 and "dev" in contraseña:
    print("Contraseña valida")
else:
    print("Contraseña insegura")