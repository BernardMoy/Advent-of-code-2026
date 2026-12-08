with open('./input.txt', 'r') as f: 
    line = [x[1:len(x)-1] for x in f.read().strip('\n').split(' ')]

def apply(cur, command): 
    if command.isdigit(): 
        cur = int(str(cur) + command)

    elif command.startswith("*"): 
        cur *= int(command[1::])

    elif command.startswith("/"): 
        cur = cur // int(command[1::])

    elif command.count("->") == 1: 
        a,b = command.split("->")
        cur = int(str(cur).replace(a,b))

    elif command == "oct": 
        cur = int(f"{cur:o}")

    elif command == "bksp": 
        if len(str(cur)) > 1: 
            cur = int(str(cur)[:-1])
        else: 
            cur = 0
    return cur

# brute force for loop 
N = len(line) 
ans = set() 
for i in range(N): 
    for j in range(N): 
        for k in range(N): 
            c1 = line[i] 
            c2 = line[j] 
            c3 = line[k] 

            ans.add( apply(apply(apply(0, c1), c2), c3)) 

print(sum(ans))

from collections import deque
q = deque([0])
ans = set() 

while q: 
    cur = q.pop() 
    for i in range(N): 
        next = apply(cur, line[i])
        if next not in ans and next < 10000: 
            ans.add(next) 
            q.append(next) 
print(sum(ans))
