# 20. Reverse a word
#
# Problem Statement:
# Read a word. Print it reversed. Idea: start with rev = "" and add each letter in FRONT.
#
# Input Format:
# One word.
# Read each value with input() and do not print any prompt text.
#
# Output Format:
# One line: the word reversed.
#
# Example:
# Input:
#   python
# Output:
#   nohtyp
#
# Constraints:
# Time limit 2000 ms · Memory 256 MB (Accepted · 6/6 tests passed · 19 ms · 3.3 MB · 1/1 points)

# Write your solution here
word = input()
rev = ""
for i in word:
    rev = i + rev
print(rev)

# another way
word = input()
rev = word[::-1]
print(rev)  