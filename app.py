n = 5

# Partie supérieure du cœur
for i in range(n):
    for j in range(n - i - 1):
        print(" ", end=" ")

    for j in range(2 * i + 1):
        print((j % 5) + 1, end=" ")

    for j in range(2 * (n - i - 1)):
        print(" ", end=" ")

    for j in range(2 * i + 1):
        print((j % 5) + 1, end=" ")

    print()

# Partie inférieure du cœur
for i in range(n * 2):
    for j in range(i):
        print(" ", end=" ")

    for j in range(4 * n - 2 * i - 1):
        print((j % 5) + 1, end=" ")

    print() 