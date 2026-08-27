from models.expense import Expense
class GestionnaireDepense :
    def __init__(self) :
        self.depenses=[]

    def ajouter(self,nom , montant , categorie ):
        '''ajouter un objet expense a la liste'''
        (self.depenses).append(Expense(nom,montant,categorie))
        print("l'objet :",Expense(nom,montant,categorie),", est ajoutee avec succes")

    def afficher(self) :
        '''afficher tous les depenses'''
        if self.depenses :
            print("liste des depenses :")
            for i in range(len(self.depenses)) :
                print(i+1, ": ",self.depenses[i].nom,"---",self.depenses[i].montant," DH ---",self.depenses[i].categorie)
        else :
            print("ils n'y a pas encore de depenses")

    def total(self) :
        '''calcul la somme des montants des depenses '''
        somme=0
        if self.depenses :
            for depense in self.depenses :
                somme = somme + depense.montant
        return f"{somme} DH"

    def filtrer_par_categorie(self,categorie) :
        '''afficher les depenses d'une categorie precise'''
        liste=[]
        for depense in self.depenses :
            if (depense.categorie).lower() == categorie.lower() :
                liste.append(depense)

        if liste :
            print(f"liste des depenses dans la categorie  {categorie } est : ")
            for depense in liste :
                print(depense)
        else :
            print("acucune depense trouve dans cette categorie")
    
    
