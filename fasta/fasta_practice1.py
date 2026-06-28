with open("gc1.fasta", "r") as f:
    lines = f.readlines()

for line in lines:
    if line.startswith(">"):
        continue

    print(line.strip())



