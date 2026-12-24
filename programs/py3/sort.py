count = int(input())
numbers = [int(input()) for _ in range(count)]
print(*sorted(numbers), sep="\n")
