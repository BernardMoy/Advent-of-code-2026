with open('input.txt', 'r') as f: 
    lines = f.read().strip().split('\n')

M, N = len(lines), len(lines[0])
s = set() 
for i in range(M): 
    for j in range(N): 
        if lines[i][j] == "#": 
            s.add((i,j))

# Brute force part 1 
# Square must be in the form (a,b) (c,d) + (a,d) (c,b) 
l = sorted(list(s))
ans = 0 
for i in range(len(l)): 
    for j in range(i+1, len(l)): 
        a,b = l[i]
        c,d = l[j]

        if (c-a) == (d-b): 
            if (a,d) in s and (c,b) in s: 
                ans += 1 
print(ans)


