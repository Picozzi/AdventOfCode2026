from collections import Counter
import csv

lists = []

with open("Day1/input.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        lists.append(int(row[0]))

counter = Counter(lists)

most_commons = counter.most_common(3)

most = 1
for item in most_commons:
    most *= item[0]

print("P1:", most)

least_commons = counter.most_common()[:-4:-1]

least = 1
for item in least_commons:
    least *= item[0]

print("P2:", least)