from charakter import Charakter

class Arena():
    def __init__(self, arena_name: str):
        #TODO: Ein leers Dicitonary für Kampfteilnehmer erstellen
        self.arena_name = arena_name
        self.kaempfer : dict[str, Charakter] = {}

    def kaempfer_beitreten(self, held: Charakter):
        # TODO: Kampfer in das dictionary aufnehmen
        pass

    @staticmethod
    def schaden_berechnen(roher_schaden: int, ziel: Charakter) -> int:
        # berechnet hp neu, wenn ein Kämpfer einen Agriff ausführt
        pass

    def isinstance(ziel, Krieger) -> bool:
        # TODO: Prüfen, ob das Ziel ein Krieger ist, wenn ja dann müsste self.ruestung berücksichtigt werden
        pass

    def duell_runde(self, angreifer_name: str, verteidiger_name: str):
        # TODO: Statusmeldungen, was gerade passiert und wer wem Lebenspunkte abzieht
        pass

    def rangliste(self) -> list[Charakter]:
        # Einfache Siegerehrung
        pass