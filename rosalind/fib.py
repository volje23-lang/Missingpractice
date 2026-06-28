n = 30
k = 4

prev2 = 1 
prev1 = 1

for month in range(3, n + 1):
    current = prev1 + prev2 * k
    prev2 = prev1
    prev1 = current

print(prev1)
