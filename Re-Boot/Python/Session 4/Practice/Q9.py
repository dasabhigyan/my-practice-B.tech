# Question 9: Sum of even numbers up to n
total = 0
i = 2
n = int(input())
while i <= n:
    total += i
    i += 2
print(total)