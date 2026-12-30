import random
number = int(input("how many dice to roll? "))
total = 0
for i in range(number):
    dice = random.randint(1,6)
    total += dice
print("The sum of the dice is:", total)



