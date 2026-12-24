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

    # Write in chunks to keep memory use low for large N
    chunk = 1 << 16
    for lo in range(0, n + 1, chunk):
        hi = min(lo + chunk, n + 1)
        lines = [str(k) for k in range(lo, hi) if sieve[k]]
        if lines:
            sys.stdout.write("\n".join(lines) + "\n")


main()
