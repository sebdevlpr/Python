# Actividad: Mi ficha personal usando diccionarios

perfil = {
    "nombre": "Sebastian",
    "edad": 15,
    "curso": "10",
    "favorito": "Programacion"
}

print("Datos iniciales:", perfil)

# Agregar nueva clave ciudad
perfil["ciudad"] = "Bogota"

# Modificar el valor de favorito
perfil["favorito"] = "Desarrollo de videojuegos"

# Eliminar la clave curso
del perfil["curso"]

print("Diccionario final:", perfil)
