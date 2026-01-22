from math import pi

class Cercle:
    def __init__(self, rayon):
        self.rayon = rayon
    def calcul_aire(self):

        self.aire = pi * int(self.rayon)**2
        return self.aire
    def calcul_circonference(self):
        self.circonference = 2*pi*int(self.rayon)
        return self.circonference

cercle1 = Cercle(input("Quel est le rayon? "))
print(cercle1.calcul_aire())
print(cercle1.calcul_circonference())



