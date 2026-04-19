graph = {"S" : ["A","B","D"],
        "A" :["C"],
        "B":["D"],
        "D":["D","G"],
        "C":["G"],
        "G":[]
         }
def BFS(graph,start,goal):
    visited = []
    queue = [[start]]
    while queue :
        path = queue.pop(0)
        node = path[-1]
        if node in visited :
            continue
        visited.append(node)
        if node == goal :
            return path
        negih = graph.get(node,[])
        for i in negih :
            new_path = path.copy()
            new_path.append(i)
            queue.append(new_path)
solution = BFS(graph,'S','G')
print(solution)

