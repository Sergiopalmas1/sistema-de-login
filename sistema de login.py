# Ejercicio 4: Sistema de login

usuario_correcto = "sergio palma"
contrasena_correcta = "sergio.1"

usuario = input("Ingrese su usuario: ")
contrasena = input("Ingrese su contraseña: ")

if usuario == usuario_correcto and contrasena == contrasena_correcta:
    print("Bienvenido")
elif usuario != usuario_correcto and contrasena != contrasena_correcta:
    print("Datos inválidos")
elif usuario != usuario_correcto:
    print("Usuario no encontrado")
else:
    print("Contraseña incorrecta")