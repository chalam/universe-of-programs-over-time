count = int(input())
numbers = [int(input()) for _ in range(count)]
print(*sorted(numbers, key=lambda n: (abs(n) % 10, n)), sep="\n")
