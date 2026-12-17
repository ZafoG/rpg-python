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

    # Chars erstellen
    gandalf = Krieger("Gandalf", 100, 50)
    leonard = Magier("Leonard", 100, 20)

    # Kämpfer in die Arena hinzufügen
    wald.kaempfer_beitreten(gandalf)
    wald.kaempfer_beitreten(leonard)

    # Überprüfen, ob die Chars auch in dem Dictionary sind
    for held in wald.kaempfer:
        print(held)

    # Duell Runden bis einer kampfunfähig ist
    wald.duell_runde(gandalf.name, leonard.name)
    wald.duell_runde(gandalf.name, leonard.name)
    wald.duell_runde(gandalf.name, leonard.name)
    wald.duell_runde(gandalf.name, leonard.name)

    # Siegerehrung mit Platzierung
    for platz, held in enumerate(wald.rangliste(), start=1):
        print(f"Platz {platz}: {held}")