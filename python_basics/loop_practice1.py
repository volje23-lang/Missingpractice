arr = [1, 3, 7]
for x in arr:
    print(x)


arr = [4, 8, 10, 12]

sum = 0

for i in arr:
    sum += i

print(sum)


arr = [4, 8, 10, 2]

for i in arr:
    if i >= max(arr):
        print(i)


dna = "ATGCGTAA"

print(dna.count("G"))

for i in dna:
    print(i)

g_count = 0

for i in dna:
    if i == "G":
        g_count += 1

print(g_count)

