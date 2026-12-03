# Ejercicios con ciclos for y while

# 1. Tabla de multiplicar con ciclo while
numero = int(input("Introduce un numero: "))
i = 1

print(f"\nTabla del {numero} con while:")
while i <= 10:
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")
    i += 1

# 2. Numeros del 10 al 1 en reversa con ciclo for
print("\nNumeros del 10 al 1 en reversa:")
for n in range(10, 0, -1):
    print("Numero:", n)

# 3. Numeros pares del 2 al 20 con ciclo while
print("\nPares del 2 al 20:")
contador = 2
while contador <= 20:
    print(contador)
    contador += 2
