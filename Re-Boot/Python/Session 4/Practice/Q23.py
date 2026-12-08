# Question 23: Sum of odd numbers up to n
userInput = int(input())
i = 1
total = 0
while i <= userInput:
    total += i
    i += 2
print(total)