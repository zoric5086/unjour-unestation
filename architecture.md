archive en dict dans un fichier a part pars ligne de metro
module random pour les questions


boucle while

faire une premiere version terminal only

QCM reponse que des nom de stations
Sur quelle ligne vous voulez etre interogé
pour tester ligne 1 et ancienne 11


exemple de question:
    Quel est la station la plus frequeté de Paris
    Ou descendre pour aller a la tour effeil
    Quelle est le nom de la gare sur la ligne 1
    Quel station mene DANS le louvre
    Quel station est en dessous de l'obelix

par ligne de metro 1:14


dans archive.py:
    dictionnaire des questions, reponses, indices
    question sous forme de QCM donc la bonne reponse + 3 reponse tiré de 'archive/all_station' au hasard avec le module random

dans app.py
    les fonctions:
        def question():
            doit poser une question aleatoire de archive
            proposer 4 reponse possible
            une fois que l'utilisateur a choisis comparer sa reponse et la bonne reponse
                si bien repondu = message de felicitation et score + 1
                si mal repondu = message genre "dommage" et donner la bonne reponse, score reste le meme

        def mode_auteur():
            peut ajouter une question, une station et un indice qui sera ajouté et stocké dans archive.py
            sous forme de 3 input demandé a l'utilisateur
