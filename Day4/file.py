import csv

lines = []
with open("Day4/input.csv", newline="") as file:
    reader = csv.reader(file)
    for row in reader:
        lines.append(row[0])

def check(length, line, i):
        modulo = length % i

        if(modulo != 0):
            line = line + "?" * (i - modulo)
        holding_breakup = []
        mult = (int)(len(line) / i)
        for x in range(0, mult):
            holding = []
            for a in range(0, i):
                popped_char = line[0] 
                line = line[1:]    
                holding.append(popped_char)
            holding_breakup.append(holding)

        for a in range(0, i):
            vals = ""
            for segment in holding_breakup:
                if(vals == "" and segment[a] != "?"):
                        vals = segment[a]
                if segment[a] != "?" and vals != "" and segment[a] != vals:
                    return False

        return True

tots = []

for line in lines:
        length = len(line)
        
        for b in range(1, length + 1):
            if(check(length, line, b)):
                tots.append(b)
                break
                
            
print("p1:", sum(tots))


bigline = ""

for x in lines:
     bigline += x

length = len(bigline)

for b in range(1, length + 1):
    if(check(length, bigline, b)):
        print("p2", b)
        break




