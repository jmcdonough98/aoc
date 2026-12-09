from math import sqrt

def invert_cipher(i,s, l):
    if i < l:
        return s[i]
    else:
        n = int( (sqrt(8*(i-l) + 1) - 1) / 2)
        k = i - l - (n * (n+1)) // 2 
        return invert_cipher(2*n - k, s, l)
def ans(seed, start, length):
    l = len(seed)
    return "".join(invert_cipher(i, seed, l) for i in range(start - 1, start + length - 1))


# Test
# seed = "abcde"
# start = 60
# length = 8

# Input
seed = "mrsnwqfb"
start = 1631
length = 16

print("Part 1:", ans(seed, start, length))
print("Part 2:", ans(seed, start + 100000000000000, length))