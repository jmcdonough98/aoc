lines = open('input.txt').read().split()
d = {}
for l in lines:
    if l in d:
        d[l] += 1
    else:
        d[l] = 1
s_ids = sorted(d, key = lambda x: d[x], reverse=True)

print(f"Part 1: {int(s_ids[0]) * int(s_ids[1]) * int(s_ids[2])}")
print(f"Part 2: {int(s_ids[-1]) * int(s_ids[-2]) * int(s_ids[-3])}")
