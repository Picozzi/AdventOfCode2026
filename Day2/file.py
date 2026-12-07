from collections import Counter
import csv
from math import dist

def distance(a):
    waypoint = "roygbv"

    dist = 0
    before = 0
    for char in a:
        x = waypoint.find(char)

        v = x - before
        before = x

        if(v <= 0):
            v += 6

        dist += v
    return dist
    
inputs = ""

with open("Day2/input.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        inputs += row[0]

#P1
print("P1:", distance(inputs))

#P2
s = Counter(inputs)
p2input = 'r' * s["r"] + 'v' * s["v"] + 'b' * s["b"] + 'g' * s["g"] + 'y' * s["y"] + 'o' * s["o"]

print("P2:", distance(p2input))