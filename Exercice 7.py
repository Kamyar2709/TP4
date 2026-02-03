import random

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
    def attaquer(self, cible):
        print("\nL'héros attaque le Kobold!")
        lance_de = random.randint(1, 20)
        if lance_de == 20:
            cible.subir_dommage(random.randint(1, 8))
            print("L'attaque critique!")
            print(f"Points de vie: {self.pts_vie}")
        elif 2 <= lance_de <= 19:
            if lance_de > self.classe_armure:
                print("L'attaque perce l'armure!")
                cible.subir_dommage(random.randint(1, 6))
                print(f"Points de vie: {self.pts_vie}")
            else:
                print("L'attaque ne fonctionne pas: l'armure n'est pas percé!")
                print(f"Points de vie: {self.pts_vie}")
        elif lance_de == 1:
            print("L'attaque est raté!")
            pass
            print(f"Points de vie: {self.pts_vie}")
    def subir_dommage(self, qte_dommage):
        self.pts_vie -= qte_dommage



k = Kobold()
h = Heros()
h.afficher_caracteristiques()
k.afficher_caracteristiques()
h.attaquer(k)

class SacADos:
    def __init__(self, nom, quantite):
        self.liste_item = []
        self.nom = ""
        self.quantite = int

    def ajouter_item(self):
        self.Item = ""
        self.liste_item.append(self.Item)

    def retirer_item(self):
        if self.quantite > 0:
            self.liste_item.remove(self.Item)
