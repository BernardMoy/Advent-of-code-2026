with open("./input.txt", 'r') as f: 
    lines = f.read().strip().split('\n')

seed = lines[0][6:]
original_seed = seed[:]
start = int(lines[1][16:]) 
ln = int(lines[2][17:]) 
cur = 0 

while len(seed) < start+ln: 
    part = seed[cur:cur+cur+1]
    seed += part[::-1]
    cur += 1 

print(seed[start-1:start+ln-1])


# abcde a cb edc aced ... --> N + (1+2+3+...)
N = len(original_seed) 

# find the segment (length) that generated the target letter 
def helper(pos): 
    while pos > N: 
        l, h = 1, pos 
        while l < h: 
            m = (l+h)//2
            if N+m*(m+1)//2 >= pos: 
                # search left 
                h = m
            else: 
                l = m+1 


        # the length up to the start of the segment = original original_seed +  sum of first l-1 numbers 
        x = N+ l*(l-1)//2 

        # offset respective to the start of the segment 
        offset = pos-x 

        # the starting point of the segment it is copied from is l, 
        # the legnth of the segment it is copied from, is also l, 
        # hence 2l - offset (-offset because it is reversed)
        pos = 2*l-offset
    return original_seed[pos-1]

start += 100000000000000
print(''.join([helper(x) for x in range(start, start+ln)])) 