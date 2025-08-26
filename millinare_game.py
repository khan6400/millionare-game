from questions import load_questions
import re

def user_input():
    while True:
        take_input = input(f"Answer the question, {name}: ").strip().lower()
        if take_input not in ["a", "b", "c", "d"]:
            print("Please only answer in A,B,C or D!")
        else:
            return take_input

def game_logic():
    score = 0
    high_score = 0
    ques = load_questions()
    for x, item in enumerate(ques, start=1):
        print("#########################################################################################################")
        print(f"Question no.{x}.........Dificulty: {item["difficulty"]}.........Prize: {item['prize']}:\n-------------{item['question']}----------------------------")
        for options in item['options']:
            print(options, end="    ")
        print("\n#########################################################################################################")
        answer_taken = user_input()
        if answer_taken == item["correct"].lower():
            score += item['prize']
            print(f"Correct! Your score: {score}")
            high_score += 1
        else:
            score = score * 0
            print(f"Wrong...correct answer is {item['correct']}")
            break
    final_output(score)
    high_score_value = high_score_save(high_score)
    print(f"Questions got right= {high_score} out of 20")
    print(f"Highest number of Questions got right= {high_score_value[0]}")

def final_output(score):
    if score> 0:
        print("******************")
        print(f"You win with score: {score}!")
        print(f"Congratulations! {name}")
        print("******************")
    else:
        print("******************")
        print("You lose the game!")
        print(f"Score:{score}")
        print("******************")
    
    
def high_score_save(high_score):
        try:
            with open("highscore.txt", "r") as file:
                previous_score = file.read().strip()
                score_in_previous = re.findall(r'\d+', previous_score)
                if score_in_previous:
                    previous_score = score_in_previous
                else:
                    previous_score = [0]
        except (FileNotFoundError, ValueError):
            previous_score = [0]
        if int(previous_score[0]) < int(high_score):
            with open("highscore.txt", "w") as file:
                file.write(str(f"Highest no. of questions got right= {high_score}"))
            previous_score = high_score
        return previous_score

while True:
    name = input("State your name chalenger!").strip().title()
    if not name:
        print("Please enter your name!")
    else:
        print(f"Welcome to the game {name}!")
        game_logic()
        break