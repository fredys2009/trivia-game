"""
Filename: trivia_game.py
Author: <Carcamo, Fredys>
Created: <09/11/YYYY>
Instructor: Holtslander
"""

# score = 0
# correct = 0
#
# q1 = input("What is the capital of France.\n").lower()
# if q1 == "paris":
#     score = score + 2
#     correct = correct + 1
# else:
#     if score > 0:
#         score = score - 1
#
#
# print(score, correct)

score = 0
correct = 0

q1 = input("What is the capital of Spain?\n").lower()
if q1 == "madrid":
    score = score + 1
    correct = correct + 1
else:
    if score > 0:
        score = score - 1


q2 = input("What is the largest country by land area?\n").lower()
if q2 == "russia":
    score = score + 1
    correct = correct + 1
else:
    if score > 0:
        score = score - 1


q3 = input("What is the chemical symbol for water?\n").lower()
if q3 == "h2o":
    score = score + 1
    correct = correct + 1
else:
    if score > 0:
        score = score - 1


q4 = input("Whats the first letter of the alphabet?\n").lower()
if q4 == "a":
    correct = correct + 1
    score = score + 1
else:
    if score > 0:
        score = score - 1


q5 = input("In what year did the titanic sink?\n").lower()
if q5 == "1912":
    correct = correct + 1
    score = score + 1
else:
    if score > 0:
        score = score - 1


q6 = input("What year did Berlin wall fall?\n").lower()
if q6 == "1989":
    correct = correct + 1
    score = score + 1
else:
    if score > 0:
        score = score - 1


q7 = input("What is the biggest sea animal?\n").lower()
if q7 == "blue whale":
    correct = correct + 1
    score = score + 1
else:
    if score > 0:
        score = score - 1


q8 = input("in what year did obama became president of the USA?\n").lower()
if q8 == "2008":
    correct = correct + 1
    score = score + 1
else:
    if score > 0:
        score = score - 1


q9 = input("what animal is nicknamed the king of the jungle?\n").lower()
if q9 == "lion":
    correct = correct + 1
    score = score + 1
else:
    if score > 0:
        score = score - 1








print(score, correct)







