import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    nums = sorted(map(int, data[1:n + 1]))
    if nums:
        sys.stdout.write("\n".join(map(str, nums)) + "\n")


if __name__ == "__main__":
    main()
