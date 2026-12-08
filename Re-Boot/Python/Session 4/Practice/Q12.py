# Question 12: Average of n numbers
userInput = int(input())
i = 1
total = 0
while i <= userInput:
    n = int(input())
    total += n
    i += 1
print(total/userInput)