def calculadora():
    while True:
        print("\n--- CALCULADORA ---")
        try:
            num1 = float(input("Introduce el primer número: "))
            num2 = float(input("Introduce el segundo número: "))
        except ValueError:
            print(" Error: Debes introducir números válidos.")
            continue

        print("Operaciones disponibles:")
        print("1. Suma (+)")
        print("2. Resta (-)")
        print("3. Multiplicación (*)")
        print("4. División (/)")
        print("5. Salir")

        opcion = input("Selecciona una operación: ")

        if opcion == "1" or opcion == "+":
            print(f"Resultado: {num1 + num2}")
        elif opcion == "2" or opcion == "-":
            print(f"Resultado: {num1 - num2}")
        elif opcion == "3" or opcion == "*":
            print(f"Resultado: {num1 * num2}")
        elif opcion == "4" or opcion == "/":
            try:
                print(f"Resultado: {num1 / num2}")
            except ZeroDivisionError:
                print("Error: No se puede dividir entre cero.")
        elif opcion == "5":
            print("Saliendo de la calculadora...")
            break
        else:
            print("Opción no válida.")
#EJERCICIO 2
def tabla_multiplicar():
    try:
        num = int(input("Introduce un número: "))
        print(f"\nTabla de multiplicar del {num}:")
        for i in range(1, 11):
            print(f"{num} x {i} = {num * i}")
    except ValueError:
        print(" Error: Debes introducir un número entero válido.")
#EJERCICIO 3
import random

def adivina_numero():
    secreto = random.randint(1, 100)
    print("Adivina el número (entre 1 y 100)")

    while True:
        try:
            intento = int(input("Introduce tu número: "))
        except ValueError:
            print("Debes introducir un número entero.")
            continue

        if intento < secreto:
            print("El número secreto es mayor.")
        elif intento > secreto:
            print("El número secreto es menor.")
        else:
            print(f"¡Correcto! El número era {secreto}.")
            break


# CUENTA ATRAS
def cuenta_atras(numero):
    lista=[]
    for i in range(numero):
        lista.append(numero-i)
    return lista

print(cuenta_atras(8))
