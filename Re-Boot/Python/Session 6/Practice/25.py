# 25. Predict the output
#
# Question:
# for ch in "hi":
#     print(ch * 2)
#
# What is the output of this program?
# Each option below is the complete output, line by line.
# Options:
#   Option A: hihi
#   Option B: hhii
#   Option C: hh / ii (two lines: hh, then ii)
#   Option D: h i h i
#
# Answer: Option C
# Explanation: The loop runs once per character in "hi". For ch = "h", print(ch * 2) prints "hh" on line 1; for ch = "i", print(ch * 2) prints "ii" on line 2.

for ch in "hi":
    print(ch * 2)