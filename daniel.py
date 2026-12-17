contraseñas= {
    'Daniel': 1234,
    'Mariana':5678,
    'Jose': 9012,
    'Fredo':9481,
    'Viviana':9481,
    'Geidi': 1342
}
nombre = input("Ingrese su nombre: ")
contraseña = int(input("Ingrese su contraseña: "))

if nombre in contraseñas and contraseñas[nombre] == contraseña:
    print("Bienvenido", nombre)
else:
    print('Contraseña incorrecta o usuario no encontrado')

