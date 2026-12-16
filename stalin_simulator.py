max = 3
m = 3
s = 1
stalin = "happy"
import random
dreams = 1
stalin_cost = 1

for i in range(10):
    print(f"It's time! You have ${m} out of ${max}!")
    print("How much money would you like to spend?")
    draw = input("Cards: ")
    if draw > max:
        draw = max
    elif draw < 0:
        draw = 0
    for i in range:
        if draw == 0:
            break
        else:
            draw -= 1
            card = random.randint(1,10)
            if card == 1:
                print()
                m + 1
                s + 0
            elif card == 2:
                print()
                m + 2
                s + 0
            elif card == 3:
                print()
                m + 3
                s + 0
            elif card == 4:
                print()
                m + 4
                s + 0
            elif card == 5:
                print()
                m + 0
                s + 1
            elif card == 6:
                print()
                m + 3
                s + 1
            elif card == 7:
                print()
                m + 0
                s + 3
            elif card == 8:
                print()
                m + -1
                s + -1
            elif card == 9:
                print()
                m + 1
                s + -2
            elif card == 10:
                print()
                m + -2
                s + 1
    if s > 3:
            s = 3
    elif s > -3:
        s = -3
    if m > max:
        m = max
    if stalin == "sad":
        print(f"Stalin is sad! Do you want to make him happy for ${stalin_cost}?")
        answer = input("Yes or No: ")
        if answer == "yes":
            stalin = "happy"
            m -= stalin_cost
            if m < 0:
                m = 0
        else:
            stalin = "sad"
    for i in range(dreams):
        night = random.randint(1,10)