import re 
from collections import defaultdict

def makeGraph(lines):
    e = defaultdict(set)
    for l in lines:
        vs = re.findall(r"(\d+)", l)
        v = vs[0]
        for i in range(1,len(vs)):
            e[v].add(vs[i])
            e[vs[i]].add(v)
    return e

def make_coords(e):
    N = len(e)
    coords = {}
    corner = None
    
    for v in e:
        if len(e[v]) == 2:
            corner = v
            break 
    coords[corner] = [0,0]
    u,r = list(e[corner])
    coords[r] = [1,0]
    coords[u] = [0,1]

    catalogued = 3
    boundary = set([u,r])
    while catalogued != N:
        newboundary = set()
        for v in boundary:
            for v2 in e[v]:
                if v2 not in coords:
                    newboundary.add(v2)
                    tmp = list(e[v2].intersection(boundary))
                    if len(tmp) == 2:
                        c1, c2 = tmp
                        coords[v2] = [max(coords[c1][0], coords[c2][0]) ,max(coords[c1][1], coords[c2][1])]
                    else:
                        c1 = tmp[0]
                        coords[v2] = [x+1 if x != 0 else 0 for x in coords[c1]]
                    catalogued += 1
        boundary = newboundary
    return coords

# diagonal flip
def f1(coords):
    for id in coords:
        coords[id] = [coords[id][1], coords[id][0]]
    return coords
# vertical flip
def f2(coords):
    for id in coords:
        coords[id] = [width - coords[id][0], coords[id][1]]
    return coords

# check if the current orientation of coordinates would shift correctly
def check(coords):
    return (47 - coords["1"][0] == 29 - coords["2"][0] == 56 - coords["3"][0]) and \
        (30 - coords["1"][1] == 59 - coords["2"][1] == 35 - coords["3"][1])

lines = open('input.txt').read().split('\n')
e = makeGraph(lines) 
coords = make_coords(e)
width = max(max(c) for c in coords.values())

for v in coords:
    if coords[v] == [width // 2, width // 2]:
        print("Part 1:", v)
        break

# apply dihedral symmetries to the coordinates until shifting would put 
# 1,2,3 in the right spots. 
# alternating between two reflection symmetries of the square generates the 
# entire symmetry group
for i in range(8):
    if check(coords):
        print("Part 2:", 47 - coords["1"][0] + coords["2026"][0],30 -  coords["1"][1] + coords["2026"][1])
        print(f"Checked {i} dihedral symmetries")
        break
    else:
        if i % 2:
            coords = f1(coords)
        else:
            coords = f2(coords)