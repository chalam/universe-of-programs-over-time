import sys


def main():
    data = sys.stdin.buffer.read().decode("utf-8", "surrogateescape")
    lines = data.split("\n")
    idx = 0
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx >= len(lines):
        return
    n = int(lines[idx].strip().lstrip("\ufeff"))
    totals = {}
    for line in lines[idx + 1: idx + 1 + n]:
        for pos, word in enumerate(line.split(), 1):
            totals[word] = totals.get(word, 0) + pos
    out = [
        f"{word} {total}"
        for word, total in sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))
    ]
    if out:
        sys.stdout.buffer.write(
            ("\n".join(out) + "\n").encode("utf-8", "surrogateescape")
        )


main()
