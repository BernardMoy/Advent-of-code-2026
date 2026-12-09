with open('./input.txt', 'r') as f: 
    lines = f.read().strip().split('\n')

from collections import defaultdict
adj = defaultdict(set)
for line in lines: 
    l = line.split('-')[0]
    rs = line.split('-')[1].split(',')

    for r in rs: 
        adj[l].add(r) 
        adj[r].add(l) 
# Assume the most center node have degree = 4 on 4 sides 
while len(adj) > 1: 
    # Remove ALL nodes with degree NOT = 4 
    d = {key for key, value in adj.items() if len(value) < 4}
    if not d:
        break 

    for dl in d: 
        del adj[dl]
    for key, value in adj.items(): 
        if len(value) < 4: 
            d.add(key) 
            adj.pop(key) 

    for val in adj.values():
        val.difference_update(d)

print(list(adj.keys())[0])

