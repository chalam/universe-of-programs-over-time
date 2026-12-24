import sys


def main():
    data = sys.stdin.buffer.read().decode("utf-8", errors="surrogateescape")
    lines = data.split("\n")
    first = lines[0].strip().lstrip("\ufeff") if lines else ""
    if not first:
        return
    n = int(first)
    totals = {}
    for line in lines[1:n + 1]:
        for pos, word in enumerate(line.split(), 1):
            totals[word] = totals.get(word, 0) + pos
    items = sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))
    out = "".join(f"{word} {total}\n" for word, total in items)
    sys.stdout.buffer.write(out.encode("utf-8", errors="surrogateescape"))


main()
