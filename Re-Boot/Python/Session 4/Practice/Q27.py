# Question 27: Sum of the positive numbers
userInput = int(input())
i = 1
total = 0
while i <= userInput:
    num = int(input())
    if num >= 0:
        total += num
    i+=1
print(total)