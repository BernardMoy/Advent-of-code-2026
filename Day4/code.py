with open('./input.txt', 'r') as f: 
    lines = f.read().strip().split('\n')

def helper(seq): 
    # Attempt to break down seq into chunks of any numbers 
    N = len(seq) 
    chunks = [] # in the form of v?r? --> [[[v], [?], [r], [?]], [[v,?], [r,?]], ....]

    for chunk_size in range(1, N+1): 
        cur = []
        for start in range(0, N, chunk_size):
            cur.append(seq[start:start+chunk_size])
        chunks.append(cur)

    # for each vertical element of each chunk, see if they conflict 
    # conflict = have  at least two characters that are both not ?
    for i, chunk in enumerate(chunks): 
        valid = True 
        for j in range(len(chunk[0])):  # for each vertical element
            col = [row[j] for row in chunk if j < len(row)]
            s = set(list(col)) 
            s.discard("?")
            if len(s) > 1: 
                valid = False 
                break 

        if valid: 
            return i+1
            
    return None

ans = 0 
for line in lines: 
    ans += helper(line)
print(ans)

newline = ''.join(lines)
print(
    helper(newline)
)