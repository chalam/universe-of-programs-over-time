import sys
from math import isqrt


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    if n < 2:
        return
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = 0
    sieve[1] = 0
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            start = i * i
            sieve[start::i] = bytes((n - start) // i + 1)

    out = []
    p = sieve.find(1)
    while p != -1:
        out.append(str(p))
        if len(out) >= 100000:
            sys.stdout.write("\n".join(out) + "\n")
            out = []
        p = sieve.find(1, p + 1)
    if out:
        sys.stdout.write("\n".join(out) + "\n")


main()
