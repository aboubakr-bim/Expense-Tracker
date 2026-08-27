from models.expense import Expense
from models.gestionnaire import GestionnaireDepense
from models.depensefixe import DepenseFixe

def main() :
    gestionnaire = GestionnaireDepense()
    gestionnaire.ajouter("facture eau",30,"Alimentation")
    gestionnaire.ajouter("facture electricite",40,"Alimentation")
    gestionnaire.ajouter("abonnement net",50,"entertainement")
    gestionnaire.ajouter("food",70,"nourriture")
    gestionnaire.ajouter("boisson",48,"nourriture")
    gestionnaire.ajouter("bus",60,"transport")
    print("----------------------------------")
    gestionnaire.afficher()
    print("----------------------------------")
    print("le total des depenses:")
    print(gestionnaire.total())
    print("----------------------------------")
    gestionnaire.filtrer_par_categorie("Alimentation")
    print("----------------------------------")
    depense = Expense("food",70,"nourriture")
    print(depense.est_cher())
    print("----------------------------------")
    depense_fixe= DepenseFixe("food",78,"nourriture","Mensuelle")
    print(depense_fixe)
    print("-----")
    print(depense_fixe.cout_annuel())
    print("-----")


if __name__ == "__main__" :
    main()


