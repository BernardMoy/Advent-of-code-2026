with open("./input.txt", 'r') as f: 
    graph = [list(x) for x in f.read().strip().split('\n')]

ROWS, COLS = len(graph), len(graph[0])
if graph[0][0] == ".": 
    graph[0][0] = "F" 
if graph[0][COLS-1] == ".": 
    graph[0][COLS-1] = "7"
if graph[ROWS-1][0] == ".": 
    graph[ROWS-1][0] = "L"
if graph[ROWS-1][COLS-1] == ".": 
    graph[ROWS-1][COLS-1] = "J"

changed = True 
while changed: 
    # modify the graph to insert the missing pieces 
    changed = False 
    for r in range(ROWS): 
        for c in range(COLS) : 
            if graph[r][c] != ".": 
                continue 

            if r == 0: 
                top = "#" 
            else: 
                top = graph[r-1][c] 

            if r == ROWS-1: 
                bottom = "#" 
            else: 
                bottom = graph[r+1][c] 

            if c == 0 : 
                left = "#" 
            else: 
                left = graph[r][c-1] 

            if c == COLS-1: 
                right = "#" 
            else: 
                right = graph[r][c+1] 

            # determine how many openings it has 
            top_in = top in "|7F"
            bottom_in = bottom in "|LJ"
            left_in = left in "-LF"
            right_in = right in "-7J"

            top_blocked = top == "#" or (top not in "." and not top_in)
            bottom_blocked = bottom == "#" or (bottom not in "." and not bottom_in)
            left_blocked = left == "#" or (left not in "." and not left_in)
            right_blocked = right == "#" or (right not in "." and not right_in)

            # case 1 if the edges are open, this forces the shape in the middle to match the open edges
            if left_in and right_in:
                graph[r][c] = "-"
                changed = True
            elif top_in and bottom_in:
                graph[r][c] = "|"
                changed = True
            elif top_in and right_in:
                graph[r][c] = "L"
                changed = True
            elif top_in and left_in:
                graph[r][c] = "J"
                changed = True
            elif bottom_in and right_in:
                graph[r][c] = "F"
                changed = True
            elif bottom_in and left_in:
                graph[r][c] = "7"
                changed = True

            # case 2 if 2 edges are blocked, then this force the shape in the middle to not connect to them 
            elif top_blocked and left_blocked and bottom != "#" and right != "#":
                graph[r][c] = "F"
                changed = True
            elif top_blocked and right_blocked and bottom != "#" and left != "#":
                graph[r][c] = "7"
                changed = True
            elif bottom_blocked and left_blocked and top != "#" and right != "#":
                graph[r][c] = "L"
                changed = True
            elif bottom_blocked and right_blocked and top != "#" and left != "#":
                graph[r][c] = "J"
                changed = True
            elif top_blocked and bottom_blocked:
                graph[r][c] = "-"
                changed = True
            elif left_blocked and right_blocked:
                graph[r][c] = "|"
                changed = True

ans = 0 
cost = {
    "|": 2, 
    "-": 3, 
    "F": 5, 
    "7": 7, 
    "L": 11, 
    "J": 13, 
    ".": 0, 
    "#": 0
}
for r in range(ROWS): 
    for c in range(COLS): 
        pos = (1+r+c*1000)
        ans += pos * cost[graph[r][c]]

print(ans)