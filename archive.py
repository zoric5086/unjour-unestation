"""
format: {"reponse": "" ,"question": "" , "indice": "" } avec une virgule a la fin sauf si c'est la derniere
"""

data = [
    {"reponse": "Gare du Nord" ,"question": "Quel est la station la plus frequeté de Paris ? ", "indice": "C'est une gare"},
    {"reponse": "Gare de Lyon" ,"question": "Quelle est le nom de la gare sur la ligne 1", "indice": "Elle est entre Bastille et Reuilly-Diderot"},
    {"reponse": "Concorde" ,"question": "Quel station est en dessous de l'obelix", "indice": "Commence par la lettre 'C'"},
    {"reponse": "Porte Dorée","question": "Ou desendre pour aller a la foire du trone ?", "indice": "Il y a aussi un aquarium près de la station"}
    ]
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": },
#     {"reponse": ,"question": , "indice": }
# ]

all_station = [i["reponse"] for i in data] #recupere les noms de station (on pourra les utiliser pour la fonction random pour les reponse fausse du QCM)
all_question =  [i["question"] for i in data] 


