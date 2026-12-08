# Question 25: Smallest of n numbers
userInput = int(input())
l = []
i = 1
while i <= userInput:
    num = int(input())
    l.append(num)
    i += 1
print(min(l))