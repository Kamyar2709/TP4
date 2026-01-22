import random

class Hero:
    def __init__(self, nom):
        self.hp = random.randint(1, 10) + random.randint(1, 10)
        self.force_attaque = random.randint(1, 6)
        self.force_defense = random.randint(1, 6)
        self.nom_hero = nom

    def faire_attaque(self):
        self.force_attaque + random.randint(1, 6)

    def recevoir_dommage(self, qte_dommage):
        self.dommage = qte_dommage
        self.hp -= self.dommage - self.force_defense
        print(f"Hp: {self.hp}")
    def est_vivant(self):
        self.hp > 0
        print("L'héros est vivant")

hero = Hero(input("quel est le nom de votre héro?"))
hero.faire_attaque()
hero.recevoir_dommage(random.randint(1, 6))
hero.est_vivant()

