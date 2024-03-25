#Ce que j ai changé , le 19-03-2024 :

- Integration de system de cache avec Redis pour l optimisation des requetes dans la base de donnees
- modification de quelques views en les integrant  le system de cache , les views les plus frequents
   les views modifiés sont :
               
## gallery
## index
## ProductViewSet

 ces  views et fonctions sont tous dans :  gestion/apps/Ecommerce/views


#ce que j ai changé , le 20-3-2024:

- Ajouter une fonction d aggregation pour calculer le nombre de produit pour chaque categorie:
                   =>     gestion/apps/Ecommerce/views/   def allCategory
- Ajouter une fonction d aggregation pour calculer le prix total de tous les  produits pour une categorie:
                   =>     gestion/apps/Ecommerce/views/   class CategoryView
- Ajouter un manager pour le model Produit
                    =>     gestion/apps/Ecommerce/models/   class Product

- J aurais mettre les transations , mais il semble que pour le moment , on a pas besoin de les utiliser 



[improving departement search functionality, line 28 - 34  ](gestion/apps/Ecommerce/views.py)
