import csv

graph = {}

with open("Day6/input.csv", newline="") as file:
    for row in file:
        row = row.replace("\n", "")
        arr = row.split('-')
        if "," in arr[1]:
            conns = arr[1].split(',')

            if(arr[0] not in graph):
                graph[arr[0]] = []
            
            graph[arr[0]] += (conns)
            for x in conns:
                if(x not in graph):
                    graph[x] = []
                graph[x].append(arr[0])
        else:
            if(arr[0] not in graph):
                graph[arr[0]] = []
            graph[arr[0]].append(arr[1])

            if(arr[1] not in graph):
                graph[arr[1]] = []
            graph[arr[1]].append(arr[0])


def remove_one_layer(graph):

    returnable_graph = {}

    corners = []
    edges = []
    interior = []

    for node in graph:
        val = graph[node]
        if(len(val) == 2):
            corners.append(node)
        elif(len(val) == 3):
            edges.append(node)
        else:
            interior.append(node)

    for node in interior:

        l = []

        for conns in graph[node]:
            if(conns in interior):
                l.append(conns)
            
        returnable_graph[node] = l

    return returnable_graph

while(len(graph) != 1):
    graph = remove_one_layer(graph)

print("P1:", list(graph)[0])

#I DONT LIKE GRAPHS - IM NOT DOING PART 2 LOL