class Rectangle:
    def __init__(self):
        self.longueur = ""
        self.largeur = ""
    def calcul_aire(self):
        self.longueur = input("Entrez la longueur:")
        self.largeur = input("Entrez la largeur:")
        self.aire = int(self.largeur)*int(self.longueur)

    def afficher_infos(self):
        print(f"Longueur = {self.longueur} \nLargeur = {self.largeur} \nAire = {self.aire}")

aire = Rectangle()
aire.calcul_aire()
aire.afficher_infos()