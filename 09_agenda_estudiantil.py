# Proyecto integrado: Mi Agenda Personal en Python

nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
modalidad = input("Ingrese su modalidad: ")

materias = []
n = int(input("¿Cuantas materias desea registrar?: "))

for i in range(n):
    materia = input(f"Ingrese el nombre de la materia {i + 1}: ")
    materias.append(materia)

calificaciones = {}
for materia in materias:
    nota = float(input(f"Ingrese la nota de {materia}: "))
    calificaciones[materia] = nota

def calcular_promedio(dic_notas):
    return sum(dic_notas.values()) / len(dic_notas)

promedio = calcular_promedio(calificaciones)

if promedio >= 3.0:
    desempeno = "Aprobado"
else:
    desempeno = "Reprobado"

print("\nRESULTADOS FINALES")
print(f"Nombre: {nombre}")
print(f"Edad: {edad}")
print(f"Modalidad: {modalidad}")
print("Materias y notas:")
for materia, nota in calificaciones.items():
    print(f"- {materia}: {nota}")
print(f"Promedio general: {promedio:.2f}")
print(f"Desempeño: {desempeno}")
