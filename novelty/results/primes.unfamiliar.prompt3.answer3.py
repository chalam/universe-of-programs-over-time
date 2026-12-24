import sys


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    if n < 2:
        return
    crossed = bytearray(n + 1)
    out = []
    for i in range(2, n + 1):
        if crossed[i]:
            continue
        out.append(i)
        start = 2 * i + 1
        if start <= n:
            count = (n - start) // i + 1
            crossed[start::i] = b"\x01" * count
    sys.stdout.write("\n".join(map(str, out)) + "\n")


main()
