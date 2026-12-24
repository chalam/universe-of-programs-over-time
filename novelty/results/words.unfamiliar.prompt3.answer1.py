import sys


def main():
    data = sys.stdin.buffer.read().decode("utf-8", "surrogateescape")
    lines = data.split("\n")
    idx = 0
    while idx < len(lines) and not lines[idx].strip():
        idx += 1
    if idx >= len(lines):
        return
    n = int(lines[idx].strip())
    totals = {}
    for line in lines[idx + 1: idx + 1 + n]:
        for pos, word in enumerate(line.split(), 1):
            totals[word] = totals.get(word, 0) + pos
    ordered = sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))
    out = "".join(f"{word} {total}\n" for word, total in ordered)
    sys.stdout.buffer.write(out.encode("utf-8", "surrogateescape"))


main()
