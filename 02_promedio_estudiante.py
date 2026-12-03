# Programa que solicita nombre y tres notas para calcular el promedio

nombre = input("Escribe tu nombre: ")
nota1 = float(input("Escribe la primera nota: "))
nota2 = float(input("Escribe la segunda nota: "))
nota3 = float(input("Escribe la tercera nota: "))

promedio = (nota1 + nota2 + nota3) / 3

print("Hola", nombre, "tu promedio es", promedio)
