# Question 14: Largest of n numbers
numInput = int(input())
i = 1 
largest = []
while i <= numInput:
    num = int(input())
    largest.append(num)
    i += 1
print(max(largest))