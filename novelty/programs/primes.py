n = int(input())
composite = [False] * (n + 1)
for i in range(2, n + 1):
    if not composite[i]:
        print(i)
        for j in range(2 * i + 1, n + 1, i):
            composite[j] = True
