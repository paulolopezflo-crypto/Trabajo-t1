print ("Batalla pokemon")

import random

class Entrenador:
    def __init__(self, nombre):
        self.nombre = nombre

class Pokemon:
    def __init__(self, nombre):
        self.nombre = nombre
        self.max_ataque = random.randint(20, 100)
        self.vida_max = random.randint(150, 400)
        self.vida_actual = self.vida_max

    def recuperar(self):
        # Llena la vida actual al máximo
        self.vida_actual = self.vida_max


entrenador1 = None
pokemon1 = None
entrenador2 = None
pokemon2 = None
ganadas = 0
perdidas = 0



def crearEntrenadorPokemon(num):
    """
    Crea un entrenador y su pokemon.
    num = 1 -> jugador
    num = 2 -> rival
    """
    global entrenador1, pokemon1, entrenador2, pokemon2

    nombre_entrenador = input(f"Ingrese el nombre del Entrenador {num}: ")
    nombre_pokemon = input(f"Ingrese el nombre del Pokemon {num}: ")

    if num == 1:
        entrenador1 = Entrenador(nombre_entrenador)
        pokemon1 = Pokemon(nombre_pokemon)
    else:
        entrenador2 = Entrenador(nombre_entrenador)
        pokemon2 = Pokemon(nombre_pokemon)

def valorDeAtaque(num):
    """
    Calcula el valor de ataque de un pokemon al azar
    entre 0 y su máximo de ataque.
    """
    if num == 1:
        return random.randint(0, pokemon1.max_ataque)
    else:
        return random.randint(0, pokemon2.max_ataque)

def defender(num, ataque):
    """
    Calcula la vida que queda después de recibir un ataque.
    Si el dado sale 6, el ataque se reduce a 0.
    """
    dado = random.randint(1, 6)
    if dado == 6:
        print("¡El ataque fue bloqueado por completo! (dado=6)")
        ataque = 0

    if num == 1:
        pokemon1.vida_actual -= ataque
        return pokemon1.vida_actual
    else:
        pokemon2.vida_actual -= ataque
        return pokemon2.vida_actual

def mostrar_datos(p):
    print(f"\nNombre: {p.nombre}")
    print(f"Máx Ataque: {p.max_ataque}")
    print(f"Vida Máx: {p.vida_max}")
    print(f"Vida Actual: {p.vida_actual}")



print("=== ¡Bienvenido a la Batalla Pokemon! ===")
crearEntrenadorPokemon(1)

while True:
    print("\n===== MENU =====")
    print("P - Pelear")
    print("F - Finalizar Juego")
    opcion = input("Elige una opción: ").upper()

    if opcion == "P":
        # Recuperar la vida del pokemon del jugador
        pokemon1.recuperar()

        # Crear rival
        crearEntrenadorPokemon(2)
        pokemon2.recuperar()

        print("\n--- Datos de tu Pokemon ---")
        mostrar_datos(pokemon1)
        print("\n--- Datos del Pokemon Rival ---")
        mostrar_datos(pokemon2)

        # Empieza la pelea
        turno = 1  
        while pokemon1.vida_actual > 0 and pokemon2.vida_actual > 0:
            if turno == 1:
                print("\n>>> Tu turno de atacar <<<")
                ataque = valorDeAtaque(1)
                print(f"Atacas con {ataque} puntos")
                vida_rival = defender(2, ataque)
                print(f"Vida de {pokemon2.nombre} ahora es {vida_rival}")
                turno = 2
            else:
                print("\n>>> Turno del rival <<<")
                ataque = valorDeAtaque(2)
                print(f"El rival ataca con {ataque} puntos")
                vida_jugador = defender(1, ataque)
                print(f"Vida de {pokemon1.nombre} ahora es {vida_jugador}")
                turno = 1

        # Resultado de la pelea
        if pokemon1.vida_actual > 0:
            print(f"\n¡Ganaste! {entrenador1.nombre} y {pokemon1.nombre} son los vencedores.")
            ganadas += 1
        else:
            print(f"\nPerdiste... {entrenador2.nombre} y {pokemon2.nombre} ganaron.")
            perdidas += 1

    elif opcion == "F":
        print("\n===== FIN DEL JUEGO =====")
        print(f"Entrenador: {entrenador1.nombre}")
        print("Estadísticas de tu Pokemon:")
        mostrar_datos(pokemon1)
        print(f"Encuentros Ganados: {ganadas}")
        print(f"Encuentros Perdidos: {perdidas}")
        break
    else:
        print("Opción no válida, intenta nuevamente.")
