from models.expense import Expense
class DepenseFixe(Expense) :
    def __init__(self, nom, montant, categorie,frequence):
        super().__init__(nom, montant, categorie)
        self.frequence=frequence

    def cout_annuel(self) :
        '''calcule le montant mensuel '''
        if (self.frequence).lower() == "mensuelle" :
            return f"{self.montant * 12} DH"
        
    