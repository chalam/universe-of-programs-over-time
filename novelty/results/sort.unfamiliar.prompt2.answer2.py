import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    nums = [int(x) for x in data[1:n + 1]]
    nums.sort(key=lambda x: (abs(x) % 10, x))
    if nums:
        print("\n".join(map(str, nums)))


main()
