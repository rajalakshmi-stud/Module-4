numbers = []
for i in range (10):
    n = int(input())
    numbers.append(n)
d = {}
for n in numbers:
    d[n] = [i for i in range (1, n + 1) if n % i == 0]
print ("The dictionary is : d = "   ,  d) 