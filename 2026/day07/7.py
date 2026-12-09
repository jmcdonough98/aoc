import re
from sage.rings.rational_field import QQ
from sage.matrix.constructor import matrix

def parse_ins(ins):
    # id is at x, y -> (0, id, x, y)
    # id is x,y from id2 - > (1, id, (x,y), id2)
    # id is between id1 and id2 -> (2, id, id1, id2)
    patterns = [r"([A-Z]+) is at ([-+]?\d+),([-+]?\d+)", 
                r"([A-Z]+) is ([-+]?\d+),([-+]?\d+) from ([A-Z]+)",
                r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)"]
    for i in [0,1,2]:
        m = re.match(patterns[i], ins)
        if m is not None:
            tmp = list(m.groups())
            for j in range(len(tmp)):
                try:
                    tmp[j] = int(tmp[j])
                except ValueError:
                    continue
            return tuple([i] + tmp)

def add_id(id_dict, x, N):
    if x not in id_dict:
        id_dict[x] = N 
        return id_dict, N + 1
    return id_dict, N

def makeMatrix(ins):
    # Determine list of all variables (need to run through at least once)
    # construct dictionary {id:numerical index}
    # For each instruction, we construct a linear equation on the variables
    # add the homogeneous part as a row of matrix
    # add affine part to the 'b' part
    # return (A, b, id_dictionary)
    N = 0
    id_dict = {}
    instructions = []
    for x in ins:
        xp = parse_ins(x)
        id_dict, N = add_id(id_dict, xp[1], N)
        if xp[0] == 1:
            id_dict, N = add_id(id_dict, xp[-1], N)
        if xp[0] == 2:
            id_dict, N = add_id(id_dict, xp[2], N)
            id_dict, N = add_id(id_dict, xp[3], N)
        instructions.append(xp)
    A = []
    b = []
    for xp in instructions:
        row = [0]*N
        if xp[0] == 0:
            row[id_dict[xp[1]]] = 1
            A.append(row)
            b.append([xp[2],xp[3]])
        elif xp[0] == 1:
            row[id_dict[xp[1]]] = 1
            row[id_dict[xp[-1]]] = -1
            A.append(row)
            b.append([xp[2],xp[3]])
        else: # 2 * M = L + R
            row[id_dict[xp[1]]] = 2
            row[id_dict[xp[2]]] = -1 
            row[id_dict[xp[3]]] = -1 
            A.append(row)
            b.append([0,0])
    return matrix(QQ, A), matrix(QQ,b), id_dict

_ins = open('input.txt').read().split('\n')
A, b, id_dict = makeMatrix(_ins)

soln = A.solve_right(b)
print("Part 1:", soln[id_dict["SHOVEL"]])
print("Part 2:", soln[id_dict["X"]])