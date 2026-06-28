rna = "AUGGCUUUU"

codon_table = {
    "AUG": "M",
    "GCU": "A",
    "UUU": "F"
}

protein = ""

for i in range(0, len(rna), 3):
    codon = rna[i:i+3]

    amino_acid = codon_table[codon]

    protein += amino_acid

print(protein)