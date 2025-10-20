class Personne():
    def __init__(self,nom,adresse):
        self.nom = nom
        self.adresse = adresse

    def afficher(self):
        print('Nom : ',self.nom)
        print('Adresse : ',self.adresse)


class Employe(Personne): 
    def __init__(self, nom, adresse,CNSS):
        super().__init__(nom,adresse)
        self.CNSS = CNSS   

    def afficher(self):
        super().afficher()   
        print('CNSS : ',self.CNSS)   


class Enseignant(Personne):
    def __init__(self,nom,adresse,CNOPS):
        super().__init__(nom, adresse)
        self.CNOPS = CNOPS

    def afficher(self):
        super().afficher()
        print('CNOPS : ',self.CNOPS)             


class Etudiant(Personne):
    def __init__(self,nom,adresse,CNE):
        super().__init__(nom, adresse)
        self.CNE = CNE

    def afficher(self):
        super().afficher()
        print('CNE : ',self.CNE)        


emp1 = Employe("Wael", "taghazout", "TYUIO123")
emp2 = Employe("Aya", "Casablanca", "QWERT456")

ens1 = Enseignant("Lena", "Rabat", "GHSNE001")
ens2 = Enseignant("Sara", "Marrakech", "UJSNE002")

etd1 = Etudiant("Hafsa", "Agadir", "D234561111")
etd2 = Etudiant("Farah", "Tiznit", "D337882222")


emp1.afficher()
print('\n')
emp2.afficher()

print('\n\n')

ens1.afficher()
print('\n')
ens2.afficher()

print('\n\n')

etd1.afficher()
print('\n')
etd2.afficher()