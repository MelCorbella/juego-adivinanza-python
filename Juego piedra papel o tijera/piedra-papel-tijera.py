
nombre1 = input("¿Como se llamara el jugador1?: ")
nombre2 = input("¿Como se llamara el jugador2?: ")

seguir = "si"
while seguir == "si":

    jugador1 = input(f"{nombre1} ¿Que eliges? ¿Piedra, papel o tijeras?: ").lower()
    jugador2 = input(f"{nombre2} ¿Que eliges? ¿Piedra, papel o tijeras?: ").lower()

    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"

    if jugador1 == jugador2:
        print("Ha sido un empate")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado:", nombre1)
    else: 
        print ("Ha ganado:", nombre2)

    seguir = input("¿Quieren jugar otra ronda? (si/no): ").lower()

print("Gracias por jugar")
