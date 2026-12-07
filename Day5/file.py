from itertools import product
import csv

class Calculator:

    total = 0

    def __init__(self, initial_value):
        self.total = initial_value

    def set_total(self, value):
        if value < 10000:
            self.total = value

    def value(self, value):
        s = str(self.total) + str(value)
        self.set_total(int(s))

    def multiply(self, value):
        b = self.total * value
        self.set_total(b)

    def divide(self, value):
        t = self.total /value
        self.set_total(int(t))

    def replace(self, old, new):
        s = str(self.total)
        s = s.replace(old, new)
        self.set_total(int(s))

    def oct(self):
        oct = format(self.total, 'o')
        self.set_total(int(oct))

    def backspace(self):
        s = str(self.total)

        if(len(s) == 1):
            self.set_total(0)
        else: 
            s = s[:-1]
            self.set_total(int(s))

actions = []

with open("Day5/input.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        actions = row[0].split(' ')

result1 = list(product(actions, repeat=1))
result2 = list(product(actions, repeat=2))
result3 = list(product(actions, repeat=3))

totals = []
results = result1 + result2 + result3

for result in results:
    calc = Calculator(0)

    for action in result:

        action = action.replace("[", "").replace("]", "")

        if action == "bksp":
            calc.backspace()
        elif action == "oct":
            calc.oct()
        elif "/" in action:
            calc.divide(int(action.split("/")[1]))
        elif "*" in action:
            calc.multiply(int(action.split("*")[1]))
        elif "->" in action:
            calc.replace(str(action.split("->")[0]), str(action.split("->")[1]))
        else:
            calc.value(int(action))

    totals.append(calc.total)

print("P1:", sum(set(totals)))

#P2
# totals = set()
# flag = True
# i = 1

# alreadyDone = {}

# while(flag):

#     current_set = set()

#     results = list(product(actions, repeat=i))
#     i +=1

#     for result in results:
#         initial = 0
#         all_but_last = result[:-1]
        
#         if(all_but_last in alreadyDone):
#             initial = alreadyDone[all_but_last]
        
#         calc = Calculator(initial)

#         action = result[-1].replace("[", "").replace("]", "")

#         if action == "bksp":
#             calc.backspace()
#         elif action == "oct":
#             calc.oct()
#         elif "/" in action:
#             calc.divide(int(action.split("/")[1]))
#         elif "*" in action:
#             calc.multiply(int(action.split("*")[1]))
#         elif "->" in action:
#             calc.replace(str(action.split("->")[0]), str(action.split("->")[1]))
#         else:
#             calc.value(int(action))

#         alreadyDone[result] = calc.total
        
#         current_set.add(calc.total)
    
#     if current_set.issubset(totals):
#         flag = False
   
#     totals.update(current_set)
#     x = sum(totals)

from collections import deque

visited = set([])
queue = deque([0])

while queue:
    # Remove and return the oldest node in the queue
    node = queue.popleft()

    for action in actions:
        calc = Calculator(node)
        
        action = action.replace("[", "").replace("]", "")

        if action == "bksp":
            calc.backspace()
        elif action == "oct":
            calc.oct()
        elif "/" in action:
            calc.divide(int(action.split("/")[1]))
        elif "*" in action:
            calc.multiply(int(action.split("*")[1]))
        elif "->" in action:
            calc.replace(str(action.split("->")[0]), str(action.split("->")[1]))
        else:
            calc.value(int(action))

        neighbor = calc.total  
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)

print("P2:", sum(set(visited)))
