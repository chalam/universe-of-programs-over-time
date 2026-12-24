import sys
from decimal import Decimal, ROUND_HALF_UP


def gross_cents(hours, rate):
    regular = min(hours, Decimal(40))
    overtime = max(hours - Decimal(40), Decimal(0))
    pay = (regular + overtime * Decimal("1.5")) * rate
    return int(pay.quantize(Decimal(1), rounding=ROUND_HALF_UP))


def dollars(cents):
    return "%d.%02d" % (cents // 100, cents % 100)


def main():
    lines = [ln.split() for ln in sys.stdin if ln.strip()]
    count = int(lines[0][0]) if lines else 0

    out = []
    current = None
    dept_total = 0
    grand_total = 0

    for parts in lines[1:count + 1]:
        dept = parts[0]
        name = " ".join(parts[1:-2])
        hours = parts[-2]
        rate = Decimal(parts[-1])

        if current is not None and dept != current:
            out.append("DEPT %s TOTAL %s" % (current, dollars(dept_total)))
            dept_total = 0
        current = dept

        pay = gross_cents(Decimal(hours), rate)
        dept_total += pay
        grand_total += pay
        out.append("%s %s %s %s" % (dept, name, hours, dollars(pay)))

    if current is not None:
        out.append("DEPT %s TOTAL %s" % (current, dollars(dept_total)))
    out.append("GRAND TOTAL %s" % dollars(grand_total))
    print("\n".join(out))


main()
