import csv

instructions = []

with open("Day8/input.csv", newline="") as file:
    for row in file:
        instructions.append(row.replace("\n", ""))


seed = instructions[0].split()[-1]
start = int(instructions[1].split()[-1]) + 100000000000000
length = int(instructions[2].split()[-1])

target = start + length
0
word = []

for letter in seed:
    word.append(letter)

current = len(word)

i = 1
j = 0
while(current<target):
    stack = []

    for index in range (j, j + i):
        stack.append(word[index])

    for index in range (0, i):
        word.append(stack.pop())

    current = len(word)
    j = i
    i += 1

result = "".join(word[start - 1 : start - 1 + length])

print("P1", result)






