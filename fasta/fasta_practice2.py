with open("gc2.fasta", "r") as f:
    lines = f.readlines()

result = ""

for line in lines:
    if line.startswith(">"):
        continue

    result += line.strip()

print(result)
print(len(result))
print(result.count("G"))



