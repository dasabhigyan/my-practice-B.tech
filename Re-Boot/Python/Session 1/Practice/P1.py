# P1: Read the length and breadth of a rectangle. Print its area and perimeter.
# Sample Input: 5 and 3
# Expected Output: 15 and 16

length = int(input())
width = int(input())

area = length*width
perimeter = 2*(length + width)

print(area)
print(perimeter)