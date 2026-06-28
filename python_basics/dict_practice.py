
#dictionary
gc_score = {
    "TP53": 0.95,
    "EGFR": 0.85,
    "BRCA1": 0.90
}

print(gc_score["TP53"])


#function
def show_score(gene):
    print(gc_score[gene])

show_score("EGFR")