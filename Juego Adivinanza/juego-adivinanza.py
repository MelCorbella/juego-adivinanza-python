

import random

numero_secreto = random.randint(0,100)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("Bienvenido al juego de adivinar el numero secreto")

while not adivinado:
    if not cant_intentos < cant_max_intentos:
        print("Game over. No has adivinado")
        break
    
    entrada = input("introduce un numero del 1 al 99: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("Felicidades has adivinado el numero secreto")
        adivinado = True
    elif numero < numero_secreto:
        print("el numero es mayor al ingresado")
    else:
        print("el numero es menor al ingresado")
    
    cant_intentos += 1









