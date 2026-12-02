# P7: Read a bill amount and the number of friends. Print each person's share in full rupees and the rupees left over.
# Sample Input: 1250 and 4
# Expected Output: 312 and 2

bill = int(input("Enter bill amount: "))
friends = int(input("Enter number of friends: "))
share = bill // friends
left_over = bill % friends
print(share, "and", left_over)
