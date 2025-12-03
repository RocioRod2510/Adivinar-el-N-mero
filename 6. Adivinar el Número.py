import random

numero_secreto = random.randint(1, 100)
suposicion = 0

print("Adivina el número entre 1 y 100.")

while suposicion != numero_secreto:
    suposicion = int(input("Ingresa tu suposición: "))
    if suposicion < numero_secreto:
        print("Demasiado baja. Intenta de nuevo.")
    elif suposicion > numero_secreto:
        print("Demasiado alta. Intenta de nuevo.")
    else:
        print(f"¡Correcto! Adivinaste el número {numero_secreto}.")