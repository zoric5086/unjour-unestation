import random
import archive
import json

def score():
    pass

def QCM():
    question = random.choice(archive.data)
    answer = question["reponse"]
    choices = [i for i in archive.all_station if i != answer + answer]
    random.shuffle(choices)
    print(question["question"])
    print(f"""1: {choices[0]}
2: {choices[1]}
3: {choices[2]}
4: {choices[3]}""")
    user_answer = int(input("Votre réponse: "))
    if choices[user_answer-1] == answer:
        print("Well Done !!")
    else:
        print(f"WRONG ! the answer was: {answer}")

QCM()