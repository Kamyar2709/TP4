import random
from enum import Enum
from dataclasses import dataclass

@dataclass
class Item:
    nom: str
    quantite: int

class SacADos:
    def __init__(self):
        self.liste_items = []

    def ajouter_item(self, item: Item):
        for i in self.liste_items:
            if i.nom == item.nom:
                i.quantite += item.quantite
                print(f"{item.quantite} {item.nom} ajouté")
                return
        self.liste_items.append(item)
        print(f"{item.nom} ajouté au sac")

    def retirer_item(self, nom_item, quantite):
        for i in self.liste_items:
            if i.nom == nom_item:
                if quantite > i.quantite:
                    print("Quantité insuffisant dans le sac")
                    return
                i.quantite -= quantite
                if i.quantite == 0:
                    self.liste_items.remove(i)
                print(f"{quantite} {nom_item} retiré")
                return
        print("Cet item n'est pas présent dans le sac")

    def voir_contenu(self):
        if not self.liste_items:
            print("\nLe sac est vide")
            return
        print("\nContenu du sac: ")
        for i in self.liste_items:
            print(f"-{i.nom} x {i.quantite}")

class Alignement(Enum):
    LAWFUL_GOOD = 1
    LAWFUL_NEUTRAL = 2
    LAWFUL_EVIL = 3
    NEUTRAL_GOOD = 4
    TRUE_NEUTRAL = 5
    NEUTRAL_EVIL = 6
    CHAOTIC_GOOD = 7
    CHAOTIC_NEUTRAL = 8
    CHAOTIC_EVIL = 9

def choisir_valeur():
    valeur = [random.randint(1,6), random.randint(1,6), random.randint(1,6), random.randint(1,6)]
    valeur.sort()
    valeur.pop(0)
    total = sum(valeur)
    return total

class NPC:
    def __init__(self):
        self.force = choisir_valeur()
        self.agilite = choisir_valeur()
        self.constitution = choisir_valeur()
        self.intelligence = choisir_valeur()
        self.sagesse = choisir_valeur()
        self.charisme = choisir_valeur()
        self.classe_armure = random.randint(1,12)
        self.nom = ""
        self.race = ""
        self.espece = ""
        self.pts_vie = random.randint(1,20)
        self.profession = ""
        self.alignement = random.choice(list(Alignement))

    def afficher_caracteristiques(self):
        print(f"\nForce: {self.force}")
        print(f"Agilité: {self.agilite}")
        print(f"Constitution {self.constitution}")
        print(f"Intelligence: {self.intelligence}")
        print(f"Sagesse: {self.sagesse}")
        print(f"Charisme: {self.charisme}")
        print(f"Classe_armure: {self.classe_armure}")
        print(f"Nom: {self.nom}")
        print(f"Race: {self.race}")
        print(f"Espèce: {self.espece}")
        print(f"Pts_vie: {self.pts_vie}")
        print(f"Profession: {self.profession}")
        print(f"Alignement: {self.alignement.name}")

    def est_vivant(self):
        if self.pts_vie > 0:
            print(f"{self.nom} est vivant")
        else:
            print(f"{self.nom} est mort")

class Kobold(NPC):
    def __init__(self):
        super().__init__()
        self.nom = "Kobold méchant"
        self.race = "Kobold Noir"
        self.espece = "Kobold"
        self.profession = "Mercenaire"

    def attaquer(self, cible):
        pass


    def subir_dommage(self, qte_dommage):
        self.pts_vie -= qte_dommage

class Heros(NPC):
    def __init__(self):
        super().__init__()
        self.nom = "Tom"
        self.race = "Asiatique"
        self.espece = "Humain"
        self.profession = "Héros"
        self.sac = SacADos()
    def attaquer(self, cible):
        print("\nL'héros attaque le Kobold!")
        lance_de = random.randint(1, 20)
        if lance_de == 20:
            cible.subir_dommage(random.randint(1, 8))
            print("Attaque critique!")
            print(f"Points de vie: {self.pts_vie}")
        elif 2 <= lance_de <= 19:
            if lance_de > self.classe_armure:
                print("Attaque perce l'armure!")
                cible.subir_dommage(random.randint(1, 6))
                print(f"Points de vie: {self.pts_vie}")
            else:
                print("Attaque ne fonctionne pas: l'armure n'est pas percé!")
                print(f"Points de vie: {self.pts_vie}")
        elif lance_de == 1:
            print("Attaque est raté!")
            pass
            print(f"Points de vie: {self.pts_vie}")
    def subir_dommage(self, qte_dommage):
        self.pts_vie -= qte_dommage

k = Kobold()
h = Heros()
h.afficher_caracteristiques()
k.afficher_caracteristiques()
h.attaquer(k)
h.est_vivant()
h.sac.ajouter_item(Item("Epee", 3))
h.sac.voir_contenu()
h.sac.ajouter_item(Item("Bouclier", 2))
h.sac.voir_contenu()
h.sac.retirer_item("Bouclier", 2)
h.sac.voir_contenu()