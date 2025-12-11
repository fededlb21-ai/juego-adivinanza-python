

import random


numero_secreto = random.randint(0,100)
adivinado = False
cant_intentos = 0
cant_intentos_max = 5

print("¡Bienvenido al juego de adivinar el número secreto!")

while not adivinado and cant_intentos < cant_intentos_max:
    entrada = input("Introduce un número del 0 al 99: ")
    numero = int(entrada)

    if numero_secreto == numero:
        print("¡Felicitaciones, has adivinado el número secreto!")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")

    cant_intentos += 1

if not cant_intentos < cant_intentos_max:
    print("¡Perdiste! Has superado la cantidad de intentos permitidos")