"""
format: {"reponse": "" ,"question": "" , "indice": "" } avec une virgule a la fin sauf si c'est la derniere
"""

data = [
    {
    "reponse": "Garde du Nord",
    "question": "Quel est la station la plus frequenté de Paris ?",
    "indice": "C'est une gare"
    },
    
    {
    "reponse": "Gare de Lyon",
    "question": "Quelle est le nom de la gare sur la ligne 1 ?",
    "indice": "Elle est entre Bastille et Reuilly-Diderot"
    },
    
    {
    "reponse": "Concorde",
    "question": "Quel station est en dessous de l'Obelix ?",
    "indice": "Commence par la lettre 'C' "
    },

    {
    "reponse": "La Défense",
    "question": "Où pouvons-nous voir la Grande Arche de la Fraternité ?",
    "indice":"C'est le terminus de la ligne 1."
    },
    
    {
    "reponse": "Porte Maillot",
    "question": "À quelle station se trouve le Palais des Congrès ?",
    "indice": "C'est une porte."
    },

    {
    "reponse": "Les Sablons",
    "question": " À quelle station se trouve le jardin d'aclimatation et la fondation Louis Vuitton?",
    "indice": "le nom est proche de sablé."
    },

    {
    "reponse": "Louvre Rivoli",
    "question": "Sur quelle station peut-on voir des répliques de statues directement sur les quais ?",
    "indice": "ce sont des statu du louvre " 
    },

    {
    "reponse": "Charles de Gaulle Étoile",
    "question": "À quelle station ce trouve l'arc de trionphe?",
    "indice": "elle porte le nom de Charle de gaule"
    },

    {
    "reponse": "Hotel de Ville",
    "question":"À quelle station se trouve la mairie de Paris ?",
    "indice": "C'est le nom d'un bâtiment administratif."
    },

    {
    "reponse": "Chatelet",
    "question":"À quelle station se trouve le centre commercial le plus grand de Paris ?",
    "indice": "Ça commence par un 'C'."
    },

    {
    "reponse": "Bastille",
    "question":"À quelle station se trouve l'ancienne prison de la revolution francaise ?",
    "indice": "C'est un lieu historique."
    },

    {
    "reponse": "République",
    "question":"À quelle station se trouve une statue representant marianne ?",
    "indice": "C'est une place."
    },

    {
    "reponse": "Anvers" ,
    "question": "À quelle station ce trouve le sacre coeur",
    "indice": "Ça commence avec un 'A'"
    }
]

all_station = [i["reponse"] for i in data] #recupere les noms de station (on pourra les utiliser pour la fonction random pour les reponse fausse du QCM)

