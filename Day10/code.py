with open("./input.txt", 'r') as f: 
    graphs = [[list(y) for y in x.split('\n')] for x in f.read().strip().split('\n\n')]
    
MOVES = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

from collections import deque 

# standard bfs find num of steps to reach s from start pos 
def bfs(start, graph): 
    q = deque([(start, [])]) # store the path here 
    visited = set([start])
    while q: 
        (r,c), path = q.popleft() 
        if graph[r][c] == "S": 
            return path 
        for dr, dc in [(-1, 0), (1,0), (0,-1), (0,1)]: 
            nr, nc = r+dr, c+dc 
            if graph[nr][nc] != "#" and (nr, nc) not in visited: 
                visited.add((nr, nc)) 
                q.append(((nr, nc), path+[(nr,nc)]))

ans = 1
for graph in graphs:
    cur = 0  
    paths = [] 
    rows, cols = len(graph), len(graph[0])
    for r in range(rows): 
        for c in range(cols): 
            if graph[r][c] == "@": 
                p =  bfs((r,c), graph)
                cur += len(p)
                paths.append(p) 

    ans*= cur 

    # Resolve common prefix in the paths 
print(ans)

