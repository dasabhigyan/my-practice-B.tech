# Question 24: Count multiples of 4
userInput = int(input())
i = 1
count = 0
while i <= userInput:
    if i % 4 == 0:
        count += 1
    i += 1
print(count)