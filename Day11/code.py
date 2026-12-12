with open("./input.txt", 'r') as f: 
    lines = f.read().strip().split('\n')

cur = 2026 
# FUN question :) 

for line in lines: 
    i = line.replace("acc", str(cur))
    e = i.split(" = ")[1] 
    if "if" in e: 
        left = e.split(" if ")[0]
        right = e.split(" if ")[1]

        if eval(right): 
            cur = eval(left) 

    else: 
        cur = eval(e) 

print(cur)

def intersect(range, l,h): 
    nl = max(range[0], l)
    nh = min(range[1],h)
    return (nl, nh) if nl <= nh else None 

def merge(ranges): 
    ranges= [r for r in ranges if r and r[0] <= r[1]]
    if not ranges: 
        return []
    ranges.sort() 
    cur = [ranges[0]]
    for l,h in ranges[1::]: 
        pl, ph = cur[-1] 

        # overlaps 
        if l <= ph+1: 
            cur[-1] = (pl, max(ph, h)) 

        else: 
            # new range 
            cur.append((l,h))
    return cur 

ranges= [(2026, 2026)]
for line in lines[::-1]: 
    if "if" not in line: 
        # reverse actions without if 
        if "acc +" in line: 
            n = int(line.split(" + ")[1]) 
            for i, r in enumerate(ranges): 
                ranges[i] = (r[0]-n, r[1]-n)
        if "- acc" in line: 
            n = int(line.split(" - ")[0][5::]) 
            for i, r in enumerate(ranges): 
                ranges[i] = (n-r[1], n-r[0])
    else: 
        left = line.split(" if ")[0][5::]
        right = line.split(" if ")[1] 

        updated = [] 
        for i, range in enumerate(ranges): 
            if "<" in right: 
                num = int(right.split(" < ")[1])
                # when false, then intersect each range with (num, inf) 
                updated.append(intersect(range, num, float("inf")))

                # when true, then reverse 
                # then intersect each range with (-inf, num-1)
                if "acc +" in left: 
                    n = int(left.split(" + ")[1]) 
                    inverted_range = (range[0]-n, range[1]-n)
                if "- acc" in left: 
                    n = int(left.split(" - ")[0]) 
                    inverted_range = (n-range[1], n-range[0])
                updated.append(intersect(inverted_range, -float("inf"), num-1))

            elif ">" in right: 
                num = int(right.split(" > ")[1])
                # Same code above, just inverted 
                # when false, then intersect each range with (-inf, num) 
                updated.append(intersect(range, -float("inf"), num))

                # when true, then reverse (copy code from above) then intersect each range with (num+1, inf)
                if "acc +" in left: 
                    n = int(left.split(" + ")[1]) 
                    inverted_range = (range[0]-n, range[1]-n)
                if "- acc" in left: 
                    n = int(left.split(" - ")[0]) 
                    inverted_range = (n-range[1], n-range[0])
                updated.append(intersect(inverted_range, num+1, float("inf")))

        # merge the ranges to prevent duplicate count 
        ranges = merge(updated)
ans = 0 
for r in ranges: 
    ans += r[1]-r[0]+1
print(ans)