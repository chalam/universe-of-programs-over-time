import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    nums = [int(x) for x in data[1:n + 1]]
    nums.sort(key=lambda v: (abs(v) % 10, v))
    if nums:
        print("\n".join(map(str, nums)))


main()
