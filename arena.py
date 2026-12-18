from charakter import Charakter, Krieger, Magier

class Arena():
    def __init__(self, arena_name: str):
        #TODO: Ein leers Dicitonary für Kampfteilnehmer erstellen
        self.arena_name = arena_name
        self.kaempfer : dict[str, Charakter] = {}

    def kaempfer_beitreten(self, held: Charakter):
        # TODO: Kampfer in das dictionary aufnehmen
        if held.name not in self.kaempfer:
            self.kaempfer[held.name] = held

    @staticmethod # Static, weil die Schadensberechnung unabhängig der Arena gleich funktionieren soll
    def schaden_berechnen(roher_schaden: int, ziel: Charakter) -> int:
        # berechnet hp neu, wenn ein Kämpfer einen Agriff ausführt
        if isinstance(ziel, Krieger):   
            # isinstance(var, Class) überprüft, ob ein Objekt einer bestimmten Klasse angehört
            # Die `ruestung` lädt sich immer automatisch auf
            return max(0, roher_schaden - ziel.ruestung)
        else:
            # Magier haben keine Rüstung -> voller Schaden
            return roher_schaden

    def duell_runde(self, angreifer_name: str, verteidiger_name: str):
        # TODO: Statusmeldungen, was gerade passiert und wer wem Lebenspunkte abzieht
        
        if angreifer_name not in self.kaempfer:
            print("Es gibt keinen Angreifer mit diesem Namen in dieser Arena")
            return
        if verteidiger_name not in self.kaempfer:
            print("Es gibt keinen Verteidiger mit diesen Namen in dieser Arena")
            return
            
        attack_char = self.kaempfer[angreifer_name]
        defense_char = self.kaempfer[verteidiger_name]

        if not attack_char.ist_lebendig():
            print(f"Der Angreifer {attack_char.name} ist schon kampfunfeähig")
            return
        if not defense_char.ist_lebendig():
            print(f"Der Verteidiger {defense_char.name} ist schon kampfunfähig")
            return

        # Schaden, der ausgeführt wird
        roher_schaden = attack_char.angriff()
        # Schaden, der ein wenig geringer ausfällt, falls eine Rüstung vorhanden ist
        endschaden = Arena.schaden_berechnen(roher_schaden, defense_char)
        if isinstance(defense_char, Krieger):
            if endschaden > defense_char.ruestung:
                rest_schaden = endschaden - defense_char.ruestung
                defense_char.ruestung = 0
                defense_char.hp -= rest_schaden
            else:
                defense_char.ruestung = defense_char.ruestung - endschaden
        else:
            defense_char.hp -= endschaden

        if isinstance(defense_char, Krieger):
            defense_char.anzahl_getroffen()
            
        print(f"{attack_char.name} fügt {defense_char.name} {endschaden} Schaden zu! ({defense_char})")

        

    def rangliste(self) -> list[Charakter]:
        return sorted(self.kaempfer.values(), key=lambda held: held.hp, reverse=True)