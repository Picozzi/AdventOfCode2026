from collections import Counter
import csv

grid = []

with open("Day3/input.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        grid.append(row)

def isNormalValid(current_row, current_col, dist, i):

    if(current_row + dist) >= len(grid):
        return False
    
    bottom = grid[current_row + dist]

    if bottom[0][current_col] == "#" and bottom[0][i] == "#":
        return True
    else:
        return False

def isDiagonalValid(current_row, current_col, alt_row, alt_col):
    length = len(grid)

    a = alt_row - current_row
    b = alt_col - current_col

    first_row = alt_row + b
    first_col = alt_col - a

    if(first_row >= length or first_col < 0):
        return False
    
    if grid[first_row][0][first_col] != "#":
        return False

    second_row = current_row + b
    second_col = current_col - a

    if(second_row >= length or second_col < 0):
        return False

    if grid[second_row][0][second_col] != "#":
        return False

    return True

count = 0
for row in range(len(grid)):
    for i in range(len(grid[row][0])):
        if grid[row][0][i] == "#":
            #diagonal check
            for t in range(row + 1, len(grid)):
                for j in range(i + 1, len(grid)):
                    if grid[t][0][j] == "#" and isDiagonalValid(row, i, t, j):
                        count += 1
            #normal check
            for j in range(i + 1, len(grid)):
                if grid[row][0][j] == "#" and isNormalValid(row, j, j - i, i):
                    count += 1
                    
print("P1/P2:", count)




