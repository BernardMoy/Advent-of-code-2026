with open("./input.txt", 'r') as f: 
    lines = f.read().strip().split('\n')

d = {} 
for line in lines: 
    target = line.split(' is ')[0]
    d[target] = line.split(' is ')[1] 

# Recursion
def get(char): 
    s = d[char]
    if 'at' in s: 
        return [int(x) for x in s[3:].split(',')]
    elif 'from' in s: 
        target = s.split(' from ')[1] 
        change = [int(x) for x in s.split(' from ')[0].split(',')]
        c = get(target) 
        return [c[0] + change[0], c[1] + change[1]] 
    elif 'between' in s: 
        se = s[8:]
        a = get(se.split(' and ')[0]) 
        b = get(se.split(' and ')[1]) 
        return [(a[0]+b[0])//2, (a[1] + b[1])//2]

print(str(get("SHOVEL"))[1:-1].replace(' ',''))
