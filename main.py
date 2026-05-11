class Meva:
    def __init__(self, nom):
        self.nom = nom


class Bozor:
    def __init__(self):
        self.mevalar = []

    def add_fruit(self, fruit):
        self.mevalar.append(fruit.nom)

    def info(self):
        print(self.mevalar)


m1 = Meva("Olma")
m2 = Meva("Uzum")

b1 = Bozor()
b1.add_fruit(m1)
b1.add_fruit(m2)
b1.info()
