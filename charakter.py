from abc import ABC, abstractmethod

class Charakter(ABC):
    def __init__(self, name: str, max_hp: int):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp

    @property
    def hp(self):
        # getter für die Lebensanzeige
        return self._hp

    @hp.setter
    def hp(self, wert):
        # setter für die Lebensanzeige
        if wert < 0:
            self._hp = 0            # Ein Char hat nie negative HP, sondern bei 0 ist er besiegt
        elif wert > self.max_hp:    # verhindert Heilung über dem Maximalwert
            self._hp = self.max_hp
        else:
            self._hp = wert

    def ist_lebendig(self) -> bool:
        # soll überprüfen, ob der Charakter lebt
        return self._hp > 0

    @abstractmethod
    def angriff(self) -> int:
        # der verursachte Schaden bei einem Angriff; abstrakte Methode weil jeder Angriff macht unterschiedlich viel Schaden
        pass

    def __str__(self) -> str:
        # Falls der Charakter einem Krieger entspricht
        if isinstance(self, Krieger):
            return f"{self.name} [HP: {self.hp}/{self.max_hp}] [Rüstung: {self.ruestung}]"
        # Falls der Charakter einem Magier entspricht
        elif isinstance(self, Magier):
            return f"{self.name} [HP: {self.hp}/{self.max_hp}] [Mana: {self.mana}]"
        else:
            return f"{self.name} [HP: {self.hp}/{self.max_hp}]"

class Krieger(Charakter):
    def __init__(self, name: str, max_hp: int, ruestung: int):
        super().__init__(name, max_hp)
        self.ruestung = ruestung
        self.schlagzaehler = 0
        self.max_ruestung = ruestung

    def anzahl_getroffen(self):
        if self.schlagzaehler < 2:
            self.schlagzaehler += 1
        else:
            self.ruestung = self.max_ruestung
            self.schlagzaehler = 0
    
    def angriff(self):
        # Methode muss überschrieben werden
        return 15

class Magier(Charakter):
    def __init__(self, name: str, max_hp: int, mana: int):
        super().__init__(name, max_hp)
        self.mana = mana

    def angriff(self):
        # Wenn Mana Anzeige voll ist, wird großer Schaden angerichtet
        if self.mana >= 10:
            self.mana -= 10
            return 40
        else:
            self.mana += 4
            return 20