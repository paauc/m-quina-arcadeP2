from robot import maquina

def janken():
    print("--- BENVINGUT/DA A PEDRA, PAPER, TISORA ---")
    print("")
    print("Introdueix una dificultad:")
    print("1. A 3 rondes")
    print("2. A 5 rondes")

    while True:
        mode = input("Selecciona una opció: ")
        if mode == "1":
            rondes = 3
            break
        elif mode == "2":
            rondes = 5
            break
        else:
            print("Opció no vàlida. Si us plau, tria 1 o 2.")


        punts_usuari = 0
        punts_maquina = 0   
        rondes = 0

        print(f"Comença el joc! Primer a guanyar {rondes} rondes s'emporta la victòria.")   

        while True:
             usuari = input("Jugada (pedra, paper, tisora): ").lower()

             if usuari not in ['pedra', 'paper', 'tisora']:
                        print("Jugada no vàlida. Si us plau, tria pedra, paper o tisora.")
                        continue 
                
               




def nana():
    print("--- BENVINGUT/DA A ENDEVINAR EL NÚMERO ---")
    print("He triat un número entre l'1 i el 100. Teniu 10 intents per endevinar-lo!")

    import random
    numero_secret = random.randint(1, 100)
    intents = 10

    for intent in range(1, intents + 1):
        while True:
            try:
                endevina = int(input(f"Intent {intent}/{intents}: Introdueix el teu número: "))
                if 1 <= endevina <= 100:
                    break
                else:
                    print("Si us plau, introdueix un número entre 1 i 100.")
            except ValueError:
                print("Entrada no vàlida. Si us plau, introdueix un número enter.")

        if endevina < numero_secret:
            print("Massa baix!")
        elif endevina > numero_secret:
            print("Massa alt!")
        else:
            print(f"Enhorabona! Has endevinat el número {numero_secret} en {intent} intents!")
            return

    print(f"Ho sento, no has conseguit endevinar el número {numero_secret}.")