**Expense Tracker** est une application Python développée dans le cadre de mon **Bootcamp Data Science **

--Ce projet constitue la **Semaine 1** du programme. L'objectif était de maîtriser :

- Les fondamentaux de **Python**
- La **Programmation Orientée Objet (POO)**
- Les **bonnes pratiques** de développement (architecture modulaire, documentation, versionnement)

Fonctionnalités :
	- Ajouter une dépense | Ajoute une dépense avec son nom, son montant et sa catégorie |
	- Afficher toutes les dépenses | Liste complète avec numérotation |
	- Calculer le total | Somme de toutes les dépenses enregistrées |
	- Filtrer par catégorie | Affiche les dépenses d'une catégorie spécifique |
	- Vérifier si une dépense est chère | Retourne `True` si le montant dépasse 50 DH |
	- Dépenses fixes | Gestion des abonnements avec calcul du coût annuel |
	- Montant TTC | Calcul automatique du montant avec TVA (20%) |


Architecture du projet :

Expense_tracker/
├── expense_tracker.py # Point d'entrée du programme
├── models/
│ ├── init.py
│ ├── expense.py # Classe Expense (dépense individuelle)
│ ├── depense_fixe.py # Classe DepenseFixe (hérite de Expense)
│ └── gestionnaire.py # Classe GestionnaireDepenses (collection)
├── utils/
│ ├── init.py
│ └── helpers.py # Fonctions utilitaires (à venir)
└── README.md # Documentation du projet


Technologies utilisées :

Python 3.14
Programmation Orientée Objet
VS Code
Git / GitHub
Markdown

Installation et exécution :

---- cloner :

git clone https://github.com/aboubakr-bim/Expense-Tracker.git
cd Expense-Tracker

---- exécuter :

python expense_tracker.py


--- Exemple d'exécution :

l'objet : deponse : facture eau  --- 30 DH --- Alimentation , est ajoutee avec succes
l'objet : deponse : facture electricite  --- 40 DH --- Alimentation , est ajoutee avec succes
l'objet : deponse : abonnement net  --- 50 DH --- entertainement , est ajoutee avec succes
l'objet : deponse : food  --- 70 DH --- nourriture , est ajoutee avec succes
l'objet : deponse : boisson  --- 48 DH --- nourriture , est ajoutee avec succes
l'objet : deponse : bus  --- 60 DH --- transport , est ajoutee avec succes
----------------------------------
liste des depenses :
1 :  facture eau --- 30  DH --- Alimentation
2 :  facture electricite --- 40  DH --- Alimentation
3 :  abonnement net --- 50  DH --- entertainement
4 :  food --- 70  DH --- nourriture
5 :  boisson --- 48  DH --- nourriture
6 :  bus --- 60  DH --- transport
----------------------------------
le total des depenses:
298 DH
----------------------------------
liste des depenses dans la categorie  Alimentation est : 
deponse : facture eau  --- 30 DH --- Alimentation
deponse : facture electricite  --- 40 DH --- Alimentation
----------------------------------
True
----------------------------------
deponse : food  --- 78 DH --- nourriture
-----
936 DH
-----


