d = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
s = open('input.txt').read()
ins = [0] + [d[l] for l in s]
incs = [6,1,2,3,4,5]
def apply_ins(ins):
    return sum(incs[(ins[i] - ins[i-1]) % 6] for i in range(1, len(ins)))
print("Part 1: ", apply_ins(ins))
print("Part 2: ", apply_ins(sorted(ins, key = lambda x: -x % 6)))