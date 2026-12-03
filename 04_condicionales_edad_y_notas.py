# Condicionales if - elif - else

# 1. Clasificacion por edad
edad = int(input("¿Cual es tu edad?: "))

if edad < 13:
    print("Eres un niño/a")
elif edad < 18:
    print("Eres un adolescente")
elif edad < 60:
    print("Eres un adulto")
else:
    print("Eres un adulto mayor")

# 2. Evaluacion de promedio final
promedio = float(input("\n¿Cual es tu promedio final?: "))

if promedio <= 3.0:
    print("Su promedio es bajo")
elif promedio <= 3.9:
    print("Aprobado")
elif promedio <= 5.0:
    print("Excelente desempeño")
else:
    print("Promedio no valido")
