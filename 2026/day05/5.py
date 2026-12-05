def parse_button(b):
    if b == "[oct]":
        return lambda x: int(oct(x)[2:] ,base=10 )
    elif b == "[bksp]": 
        return lambda x: x // 10
    elif b[1] == "*": #[*A]
        return lambda x: x * int(b[2:-1])
    elif b[1] == "/": #[/A]
        return lambda x: x // int(b[2:-1])
    elif b[2] == '-': #[A->B]
        return lambda x: int("".join([c if c != b[1] else b[4] for c in str(x)]))
    else: #[A]
        A = b[1:-1]
        return lambda x: 10 * x + int(A)

def p1(bs):
    seen_ints = set()
    for b1 in bs:
        for b2 in bs:
            for b3 in bs:
                seen_ints.add(b3(b2(b1(0))))
    return sum(seen_ints)

def make_graph(bs, N):
    edges = {}
    for i in range(N):
        edges[i] = set()
        for b in bs:
            tmp = b(i)
            if tmp < N:
                edges[i].add(tmp)
    return edges

def p2(bs, N):
    edges = make_graph(bs, N)
    seen = set([0])
    boundary = set([0])
    changed = True
    while changed:
        changed = False
        for n in list(boundary):
            for n2 in edges[n]:
                if n2 not in seen:
                    boundary.add(n2)
                    seen.add(n2)
                    changed = True
            boundary.remove(n)
    return sum(seen)

buttons = open('input.txt').read().split(' ')
bs = [parse_button(button) for button in buttons]
print("Part 1: ", p1(bs))
print("Part 2: ", p2(bs, 10000))