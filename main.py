from charakter import Charakter, Krieger, Magier
from arena import Arena

if __name__ == "__main__":
    """
    Arena("Kollosseum") erstellen;
    
    zwei Krieger und zwei Magier anmelden;
    
    mehrere Duelle bestreiten lassen in zweier Paaren;
    
    am Ende eine rangliste() ausgeben mit enumerate(.., start=1)
    """
    # Arena erstellen
    wald = Arena("Wald")
    print("Arena 'Wald' erstellt")

    # Chars erstellen
    gandalf = Krieger("Gandalf", 100, 50)
    leonard = Magier("Leonard", 100, 20)
    print("1 Krieger und 1 Magier erstellt")

    # Kämpfer in die Arena hinzufügen
    wald.kaempfer_beitreten(gandalf)
    wald.kaempfer_beitreten(leonard)
    print("Chars in das Dictionary der Arena aufgenommen")

    # Überprüfen, ob die Chars auch in dem Dictionary sind
    for held in wald.kaempfer:
        print(held)


    # Duell Runden bis einer kampfunfähig ist
    print("Duell 1: Nur Gandalf greift an")
    wald.duell_runde(gandalf.name, leonard.name)
    wald.duell_runde(gandalf.name, leonard.name)
    wald.duell_runde(gandalf.name, leonard.name)
    wald.duell_runde(gandalf.name, leonard.name)

    # Siegerehrung mit Platzierung
    for platz, held in enumerate(wald.rangliste(), start=1):
        print(f"Platz {platz}: {held}")

    # Abgrenzung für die Übersicht im Terminal
    print("##################################################")

    print("Duell 2: Arthur gegen Thor")

    kampfstadion = Arena("Kampfstadion")
    print("Kampfstadion erstellt")

    arthur = Krieger("Arthur", 300, 5)
    thor = Magier("Thor", 350, 9)
    print("Krieger Arthur und Magier Thor erstellt")

    kampfstadion.kaempfer_beitreten(arthur)
    kampfstadion.kaempfer_beitreten(thor)
    print("Kämpfer sind in die Arena eingetroffen")

    print("Der Kampf beginnt")
    print(arthur)
    print(thor)
    while arthur.ist_lebendig() and thor.ist_lebendig():
        kampfstadion.duell_runde(thor.name, arthur.name)
        print(arthur.schlagzaehler)
    #    Falls Thor noch steht, schlägt er zurück
        if thor.ist_lebendig():
            kampfstadion.duell_runde(arthur.name, thor.name)

    kampfstadion.duell_runde(arthur.name, thor.name)
    print("Der Kampf ist zuende")

    for platz, held in enumerate(kampfstadion.rangliste(), start=1):
        print(f"Platz {platz}: {held}")