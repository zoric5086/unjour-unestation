import random
import archive
import json


def QCM():
    score = 0
    
    question = random.choice(archive.data) #prends une question au hasard
    reponse = question["reponse"] #recupere la bonne reponse de la question selectionné au dessus
    
    choices = random.sample([i for i in archive.all_station if i != reponse], k=3) #recupere 3 mauvaises reponses au hasard de data
    
    choices.append(reponse) #rajoute la bonne reponse a la liste d'option a la fin
    random.shuffle(choices) #melange les 4 options sinon la bonne reponse est toujours en indice[3]
    
    print(question["question"]) #pose la question
    print(f"""1: {choices[0]}
2: {choices[1]}
3: {choices[2]}
4: {choices[3]}""") #propose les 4 options
    user_answer = int(input("Votre réponse (1, 2, 3 ou 4): "))
    if choices[user_answer-1] == reponse:
        print("Bien joué ! +1 point à ton score")
        score =+ 1
        return score
    else:
        print(f"Perdu ! La réponse était : {reponse}") #verifie si c'etait le bon input, ajoute au score si trouvé, donne la bonne reponse si pas trouvé

def author_mode():
    pass


score = QCM()
