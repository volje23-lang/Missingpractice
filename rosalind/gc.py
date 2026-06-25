best_gc = 0
best_id = ""

filename = "gc.fasta"

sequences = {}
current_id = ""

with open(filename, "r") as file:
    lines = file.readlines()

for line in lines:
    line = line.strip()

    if line.startswith(">"):
        current_id = line[1:]
        sequences[current_id] = ""
    else:
        sequences[current_id] += line

for seq_id, seq in sequences.items():
    g_count = seq.count("G")
    c_count = seq.count("C")
    gc_content = (g_count + c_count) / len(seq) * 100

    if gc_content > best_gc:
        best_gc = gc_content
        best_id = seq_id

print(best_id)
print(best_gc)