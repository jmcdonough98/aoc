def minimize_barcode(b):
    for d in range(1, len(b)):
        good = True
        for i in range(d):
            s = set()
            k = 0
            while i + k * d < len(b):
                s.add(b[i + k * d])
                k += 1
            # the character set is good if its size 1 or size 2 and contains ?
            if len(s) > 1 and (len(s) > 2 or "?" not in s): 
                good = False 
        if good:
            return d
    return len(b)
barcodes = open('input.txt').read().split('\n')
long_barcode = "".join(barcodes)

print("Part 1: ", sum(minimize_barcode(b) for b in barcodes))
print("Part 2: ", minimize_barcode(long_barcode))