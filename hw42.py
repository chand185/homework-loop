numbers = []
while True:
    number= input ("Enter a number:")
    if number =="":
        break
    numbers.append(int(number))
    numbers. sort (reverse=True)
print("the five greatest numbers are:")
print(numbers[:5])
