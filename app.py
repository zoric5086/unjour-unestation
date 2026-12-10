import random
import json

jsonfile = "jarchive.json" #voir pour un filepath + simple car la faut que le cd soit pile la ou est ce fichier

def update(new): #reecrit le fichier json
    with open(jsonfile, "w", encoding="UTF-8") as file:
        json.dump(new, file, ensure_ascii=False, indent=4)

def loading(): #recupere tout le fichier json
    with open(jsonfile, "r", encoding="UTF-8") as file:
        return json.load(file)
    

all_question = [i for i in loading()["archive"]]
all_station = [i["reponse"] for i in loading()["archive"]]

def QCM():
    question = random.choice(all_question) #prends une question au hasard
    reponse = question["reponse"] #recupere la bonne reponse de la question selectionné au dessus
    
    choices = random.sample([i for i in all_station if i != reponse], k=3) #recupere 3 mauvaises reponses au hasard de data
    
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
        return "TB"
    
    elif choices[user_answer-1] != reponse:
        print(f"Non, reesaye avec un indice: '{question["indice"]}'") #donne l'indice
        print(question["question"]) #repose la question
        print(f"""1: {choices[0]} 
2: {choices[1]}
3: {choices[2]}
4: {choices[3]}""") #repropose les options
        user_answer = int(input("Votre réponse (1, 2, 3 ou 4): "))#redemande une reponse
        if choices[user_answer-1] == reponse:
            print("Bravo, tu gagne 0.5 point")
            return "AB"
    else:
        print(f"Perdu ! La réponse était : {reponse}") #verifie si c'etait le bon input, ajoute au score si trouvé, donne la bonne reponse si pas trouvé


while True:
    note = QCM() #lance qcm puis stocke "ab" ou "tb"
    if note == "TB": #en fonction de note rajoute le bon nombre de pt
        content = loading()
        content["score"] +=1
        update(content)
    elif note == "AB":
        content = loading()
        content["score"] += 0.5
        update(content)
    relance = input("voulez vous rejouer ? si oui appuyez sur 'y' si non appuyez sur autre chose: ").lower() #propose de rejouer en appuyant sur y
    print(relance)
    if relance == 'y':
        pass
    else: #si pas y, break la boucle
        break

def author_mode(): #a faire, rajouter des questions au dict du json (pas compliqué faut faire un peu comme pour le score)
    pass