from dataclasses import dataclass
import random

@dataclass
class Personnage:
    force: int = random.randint(1, 20)
    dexterite: int = (random.randint(1, 20))
    constitution: int = (random.randint(1, 20))
    intelligence: int = (random.randint(1, 20))
    sagesse: int = (random.randint(1, 20))
    charisme: int = (random.randint(1, 20))

class Hero:
    def __init__(self, nom):
        self.hp = random.randint(1, 10) + random.randint(1, 10)
        self.force_attaque = random.randint(1, 6)
        self.force_defense = random.randint(1, 6)
        self.nom = nom
        self.stats = Personnage()

    def faire_attaque(self):
        return self.force_attaque + random.randint(1, 6)

    def recevoir_dommage(self, qte_dommage):
        self.dommage = qte_dommage
        self.hp -= self.dommage - self.force_defense

    def est_vivant(self):
        if self.hp > 0:
            print("Héros est vivant")
        else:
            print("Héros est mort")


hero = Hero(input("quel est le nom de votre héro?"))
hero.stats.intelligence
print(hero.nom)
hero.faire_attaque()
hero.recevoir_dommage(random.randint(1, 6))
hero.est_vivant()