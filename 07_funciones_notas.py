# Funciones para calcular promedio y evaluar desempeño

def calcular_promedio(nota1, nota2, nota3):
    promedio = (nota1 + nota2 + nota3) / 3
    return promedio

def evaluar_desempeno(promedio):
    if promedio < 3:
        print("No aprobado")
    elif 3 <= promedio < 4:
        print("Desempeño aceptable")
    else:
        print("Desempeño excelente")

nota1 = float(input("Ingrese la primera nota: "))
nota2 = float(input("Ingrese la segunda nota: "))
nota3 = float(input("Ingrese la tercera nota: "))

promedio = calcular_promedio(nota1, nota2, nota3)
print(f"Promedio: {promedio:.2f}")
evaluar_desempeno(promedio)
