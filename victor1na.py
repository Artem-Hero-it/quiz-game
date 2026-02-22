print("Здаров, это викторина на 3 вопроса")
score = 0
answer = input("столица франции")
if answer == "париж":
    print ("верно!")
    score = score + 1
else:
    print("Неверно правильно париж")

answer = input("где живет лев")
if answer == "саванна":
    print ("верно")
    score = score + 1
else:
    print("неверно, правильно саванна")
answer = input("что принято наряжать в нови год")
if answer == "елку":
    print ("да")
    score = score + 1
else:
    print("нет, правильно елку")
print("твой результат:", score, "из 3")