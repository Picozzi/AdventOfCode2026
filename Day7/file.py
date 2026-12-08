import csv

inputs = []

with open("Day7/input.csv", newline="") as file:
    for row in file:
        inputs.append(row.replace("\n", ""))

class Node:

    x = 0
    y = 0
    command = ""
    depends = []

    def __init__(self, x, y, command, depends):
        self.x = int(x)
        self.y = int(y)
        self.command = command
        self.depends = depends

map = {}

for input in inputs:

    if("at" in input):
        cmd = input.split()[-1]
        x = cmd.split(',')[0]
        y = cmd.split(',')[1]
        node = Node(x, y, "base", [])
        core = input.split()[0]
        map[core] = node
    elif("from" in input):
        cmd = input.split()[2]
        x = cmd.split(',')[0]
        y = cmd.split(',')[1]
        depends = [input.split()[-1]]
        node = Node(x, y, "from", depends)
        core = input.split()[0]
        map[core] = node
    elif("between" in input):
        cmd = [input.split()[3], input.split()[5]]
        node = Node(-1, -1, "between", cmd)
        core = input.split()[0]
        map[core] = node

shovel_route = {}

route = []

def add_to_route(core, node):

    shovel_route[core] = node
    route.append(core)

    if(len(node.depends) != 0):
        for d in node.depends:
            add_to_route(d, map[d])

#P1
KEYWORD = "SHOVEL" #P1

initial = map[KEYWORD]

add_to_route(KEYWORD, initial)

#we now have our sole shovel route

#route = list(map.keys)


f = len(route)

while(f > 0):
    instruct = route.pop()

    curr_node = map[instruct]

    if(curr_node.command == "base"):
        continue

    if(curr_node.command == "from"):
        dep = curr_node.depends[0]
        x = map[dep].x
        y = map[dep].y

        new_x = x + curr_node.x
        new_y = y + curr_node.y
        new_node = Node(new_x, new_y, "from", curr_node.depends)
        map[instruct] = new_node
        
    if(curr_node.command == "between"):
        dep1 = curr_node.depends[0]
        dep2 = curr_node.depends[1]
       
        x1 = map[dep1].x
        y1 = map[dep1].y

        x2 = map[dep2].x
        y2 = map[dep2].y

        new_x = (x1 + x2)/2
        new_y = (y1 + y2)/2
        new_node = Node(new_x, new_y, "between", curr_node.depends)
        map[instruct] = new_node

    f = len(route)

shovelX = map[KEYWORD].x
shovelY = map[KEYWORD].y


print("P1/2:", str(shovelX) + "," + str(shovelY)) 