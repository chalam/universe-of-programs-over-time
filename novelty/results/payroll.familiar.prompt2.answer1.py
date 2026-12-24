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
        dept, name, hours_text, rate_text = data[pos:pos + 4]
        pos += 4
        if current is not None and dept != current:
            out.append(f"DEPT {current} TOTAL {dept_total:.2f}")
            grand += dept_total
            dept_total = 0.0
        current = dept
        hours = int(hours_text)
        rate = int(rate_text)
        overtime = max(0, hours - 40)
        gross = (hours + overtime / 2) * rate / 100
        dept_total += gross
        out.append(f"{dept} {name} {hours_text} {gross:.2f}")
    if current is not None:
        out.append(f"DEPT {current} TOTAL {dept_total:.2f}")
        grand += dept_total
    out.append(f"GRAND TOTAL {grand:.2f}")
    print("\n".join(out))


main()
