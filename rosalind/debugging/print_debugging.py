genes = ["BRCA1", "BRCA2", "TP53"]

target_gene = "BRAF"

print("target =", target_gene)
print("genes =", genes)

for gene in genes:
    print("현재 gene =", gene)

    if gene == target_gene:
        print("found")
         

print("done searching")
        