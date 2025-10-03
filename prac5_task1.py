def find_lcs_from_algo(a, b):
    m = len(a)
    n = len(b)

    cost = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
    direction = [['n' for _ in range(n + 1)] for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                cost[i][j] = cost[i - 1][j - 1] + 1
                direction[i][j] = 'd'
            elif cost[i - 1][j] >= cost[i][j - 1]:
                cost[i][j] = cost[i - 1][j]
                direction[i][j] = 'u'
            else:
                cost[i][j] = cost[i][j - 1]
                direction[i][j] = 's'

    print("Cost and Direction Matrix")
    print("      ", end="")
    for char in b:
        print(f" {char}  ", end="")
    print()

    for i in range(m + 1):
        if i == 0:
            print("  ", end="")
        else:
            print(f"{a[i - 1]} ", end="")
        for j in range(n + 1):
            val = cost[i][j]
            dir_char = direction[i][j]
            print(f"{val:>2}{dir_char} ", end="")
        print()

    lcs_result = ""
    i, j = m, n
    while i > 0 and j > 0:
        move = direction[i][j]
        if move == 'd':
            lcs_result = a[i - 1] + lcs_result
            i -= 1
            j -= 1
        elif move == 'u':
            i -= 1
        else:
            j -= 1

    print("Final Result")
    print(f"Length of LCS = {cost[m][n]}")
    print(f"LCS = {lcs_result}")


X="AGCCCTAAGGGCTACCTAGCTT"
Y= "GACAGCCTACAAGCGTTAGCTTG"

print(f"Sequence X: {X}")
print(f"Sequence Y: {Y}\n")

find_lcs_from_algo(X, Y)