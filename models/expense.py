class Expense :
    def __init__(self , nom , montant , categorie) :
        self.nom=nom
        self.montant=montant
        self.categorie=categorie

    @property
    def montant_ttc(self) :
        ''' calculer le montant avec TVA '''

        return 1.2*self.montant

    def __str__(self) :
        ''' afficher la depense '''

        return f"deponse : {self.nom}  --- {str(self.montant)} DH --- {self.categorie}"

    def est_cher(self) :
        ''' return True si le montant est cher '''
        return self.montant > 50
    