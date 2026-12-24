import sys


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
    i = 2
    while i * i <= n:
        if sieve[i]:
            start = i * i
            sieve[start::i] = bytes((n - start) // i + 1)
        i += 1
    sys.stdout.write("\n".join(str(p) for p in range(2, n + 1) if sieve[p]) + "\n")


main()
