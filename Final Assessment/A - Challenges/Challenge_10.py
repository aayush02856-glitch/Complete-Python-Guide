# Quiz Game !

'''
Store questions with four options and an answer.
Ask them in order, allow q to quit early, give +4 for correct
and -1 for wrong, and print a review of the missed questions.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation

# Suppose the data is :
questions = {
    "Which of the following data types in Python is immutable ?"  : ['list','set','tuple','dict','c'],
    "Which of the following is a valid variable name in python ?" : ['2nd_place','my-variable','class','_my_variable','d'],
    "What is the output of the expression int(3.8) in python ?"   : ['4','3.8','3','ValueError','c'],
    "What is the result of the expression 10//3 in python ?"      : ['3.33','3','1','3.0','b'],
    "What will the output of len([1,[2,3],4]) ?"                  : ['4','2','3','5','c'],
    "Which keyword is used to immediate exit a loop ?"            : ['continue','exit','break','stop','c']
}

character = ['A','B','C','D']   # Options
score = 0                       # Initial Score

correct = []
missed  = []
wrong   = []

for question, num1 in zip(questions,range(1,7)) :
    print(f"{num1:<2}{question}")

    for char, num2 in zip(character,range(4)):
        print(f"{char:^6}{questions[question][num2]}")

    answer = input("Answer (A/B/C/D) : ").lower()
    if answer == questions[question][4]:
        score += 4
        correct.append([question,questions[question][4]])
    elif answer == '' :
        missed.append([question,questions[question][4]])
    elif answer == 'q':
        print("NOTE : You quit the game !")
        break
    else : 
        score -= 1
        wrong.append([question,questions[question][4]])

print('-'*60)
print(f"SCORE : {score} out of 24 ")

print('-'*60)
print("Correct Questions !")
for question in correct :
    print(question[0]     ,question[1])

print('-'*60)
print("Missed Questions !")
for question in missed :
    print(question[0]     ,question[1])

print('-'*60)
print("Wrong Questions !")
for question in wrong :
    print(question[0]     ,question[1])