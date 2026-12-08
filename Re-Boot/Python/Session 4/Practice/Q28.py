# Question 28: Sum of multiples of 3
userInput = int(input())
i = 1
total = 0
while i <= userInput:
    if i % 3 == 0:
        total += i
    i+=1
print(total)