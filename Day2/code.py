with open('input.txt', 'r') as f: 
    line = f.read().strip() 

from collections import Counter

d = {
    "r": 0, 
    "o": 1, 
    "y": 2, 
    "g": 3, 
    "b": 4, 
    "v": 5
}

def get_distance(a,b): 
    va = d[a] 
    vb = d[b] 

    if vb-va>0: 
        return vb-va 
    elif vb==va: 
        return 6 
    else: 
        return vb-va+6

ans = 0 
cur = 'r'
for i in range(len(line)): 
    ans += get_distance(cur, line[i])
    cur = line[i]

print(ans)

# group same letters together, those have score of (N-1)*6
# the letter groups optimally come in the order r v b g y o, with each transition score 5, total score +25
c = Counter(line)
ans = 0 
for key, value in c.items(): 
    ans += (value-1)*6 
print(ans+5*len(c))