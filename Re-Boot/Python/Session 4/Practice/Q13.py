# Question 13: Count the even numbers
userInput = int(input())
i = 1 
count = 0

while i <= userInput:
    num = int(input())
    if num%2 == 0:
        count += 1
    i += 1
print(count)