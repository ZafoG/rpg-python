from abc import ABC, abstractmethod

class Charakter(ABC):
    def __init__(self, name: str, max_hp: int):
        pass

    @property
    def hp(self):
        # getter für die Lebensanzeige
        pass

    @hp.setter
    def hp(self, wert):
        # setter für die Lebensanzeige
        pass

    def ist_lebendig(self) -> bool:
        # soll überprüfen, ob der Charakter lebt
        pass

    @abstractmethod
    def angriff(self) -> int:
        # der verursachte Schaden bei einem Angriff
        pass

    def __str__(self) -> str:
        # ein print des Status z.B. (BESIEGT)
        pass

class Krieger(Charakter):
    def __init__(self, name, max_hp, ruestung):
        super().__init__(name, max_hp)
        self.ruestung = ruestung

    def angriff(self):
        # Methode muss überschrieben werden
        pass

    