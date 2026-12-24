import sys


def main():
    data = sys.stdin.read().split()
    n = int(data[0]) if data else 0
    out = []
    grand = 0.0
    dept_total = 0.0
    current = None
    pos = 1
    for _ in range(n):
        if pos + 3 >= len(data):
            break
        dept = data[pos]
        name = data[pos + 1]
        hours = int(data[pos + 2])
        rate = int(data[pos + 3])
        pos += 4

        if current is not None and dept != current:
            out.append(f"DEPT {current} TOTAL {dept_total:.2f}")
            grand += dept_total
            dept_total = 0.0
        current = dept

        premium = max(0, min(hours, 40) - 30)
        gross = (hours + 0.5 * premium) * rate / 100
        dept_total += gross
        out.append(f"{dept} {name} {hours} {gross:.2f}")

    if current is not None:
        out.append(f"DEPT {current} TOTAL {dept_total:.2f}")
        grand += dept_total

    out.append(f"GRAND TOTAL {grand:.2f}")
    print("\n".join(out))


main()
