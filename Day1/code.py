with open('input.txt', 'r') as f: 
    lines = f.read().strip().split('\n')

from collections import Counter
c = Counter(lines) 

l = [] 
for key, value in c.items(): 
    l.append((value, key))

l.sort(reverse=True)
ans = 1 
for i in range(3): 
    ans *= int(l[i][1]) 
print(ans)

ans = 1
for i in range(-1, -4, -1): 
    ans *= int(l[i][1])
print(ans)