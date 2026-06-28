def greet(name):
    print("hi", name)

greet("Judith")

def greet(name):
    print("welcome", name)

greet("Soohyun")

def add(a, b):
    return a + b

x = add(3, 6)

print(x + 9)

def dna_length(seq):
    return len(seq)

n = dna_length("ATGC")

if n > 3:
    print("long")
