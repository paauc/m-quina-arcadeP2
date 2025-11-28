def menu():
    print("-- BENVINGUT/DA AL MINI ARCADE --")
    print("1. Jugar a Pedra, Paper, Tisora")
    print("2. Jugar a endevinar el Número")
    print("S. Sortir")

if __name__ == "__main__":
    while True:
        menu ()
        opcio = input ("Selecciona una opció")

        if opcio == "1":
            from jocs import janken
            janken()
        elif opcio == "2":
            from jocs import nana
            nana()
        elif opcio == "s" or opcio == "S":
            print("Gràcies per jugar! Fins aviat!")
            break   
            
