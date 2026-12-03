# Mini calculadora y comparador de dos numeros enteros

num1 = int(input("Ingresa el primer numero entero: "))
num2 = int(input("Ingresa el segundo numero entero: "))

print("\n--- Operaciones Aritmeticas ---")
print(f"{num1} + {num2} = {num1 + num2} (Se estan sumando dos numeros enteros)")
print(f"{num1} - {num2} = {num1 - num2} (Se estan restando dos numeros enteros)")
print(f"{num1} * {num2} = {num1 * num2} (Se estan multiplicando dos numeros enteros)")
print(f"{num1} / {num2} = {num1 / num2} (Se estan dividiendo dos numeros enteros)")
print(f"{num1} // {num2} = {num1 // num2} (Se esta dividiendo en enteros)")
print(f"{num1} % {num2} = {num1 % num2} (Residuo)")
print(f"{num1} ** {num2} = {num1 ** num2} (Se estan potenciando dos numeros enteros)")

print("\n--- Comparacion ---")
print(f"{num1 == num2} (Los numeros son iguales)")
print(f"{num1 != num2} (Los numeros son diferentes)")
print(f"{num1 > num2} (El primer numero es mayor)")
print(f"{num1 < num2} (El segundo numero es mayor)")
print(f"{num1 >= num2} (El primer numero es mayor o igual que el segundo)")
print(f"{num1 <= num2} (El primer numero es menor o igual que el segundo)")
