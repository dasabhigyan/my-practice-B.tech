# Question 17: Sum of squares
n = int(input())
i = 1
total = 0

while i <= n:
    total += (i**2)
    i+=1
print(total)