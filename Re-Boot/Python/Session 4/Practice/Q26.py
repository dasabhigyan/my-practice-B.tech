# Question 26: Count the negative numbers
userInput = int(input())
i = 1
count = 0
while i <= userInput:
    num = int(input())
    if num < 0:
        count += 1
    i += 1
print(count)