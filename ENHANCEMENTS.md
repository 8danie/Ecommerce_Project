#Ce que j ai changé , le 19-03-2024 :

- Integration de system de cache avec Redis pour l optimisation des requetes dans la base de donnees
- modification de quelques views en les integrant  le system de cache , les views les plus frequents
   les views modifiés sont :
               
## gallery
## index
## ProductViewSet

 ces  views et fonctions sont tous dans :  gestion/apps/Ecommerce/views
