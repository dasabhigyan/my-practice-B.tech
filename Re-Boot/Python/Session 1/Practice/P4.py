# P4: Read principal, rate and time. Print the simple interest (P * R * T / 100).
# Sample Input: 1000, 5, 2
# Expected Output: 100.0

principal = int(input())
rate = int(input())
time = int(input())

interest = (principal * rate * time)/100

print(interest)