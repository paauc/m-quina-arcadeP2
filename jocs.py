from robot import maquina

def janken():
    print("--- BENVINGUT/DA A PEDRA, PAPER, TISORA ---")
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
                        print("Jugada no vàlida. Si us plau, tria pedra, paper o tisora.")d
                        continue