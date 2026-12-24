import sys
from fractions import Fraction


def gross_cents(hours, rate):
    """Gross pay in whole cents, rounded half up; time and a half over 40."""
    overtime = max(hours - 40, Fraction(0))
    pay = rate * (hours + overtime / 2)
    return int(pay + Fraction(1, 2))


def dollars(cents):
    return "%d.%02d" % (cents // 100, cents % 100)


def main():
    lines = [ln.split() for ln in sys.stdin if ln.strip()]
    if not lines:
        print("GRAND TOTAL 0.00")
        return

    count = int(lines[0][0])
    out = []
    current = None
    dept_total = 0
    grand_total = 0

    for fields in lines[1:count + 1]:
        dept = fields[0]
        name = " ".join(fields[1:-2])
        hours_text = fields[-2]
        pay = gross_cents(Fraction(hours_text), Fraction(fields[-1]))

        if current is not None and dept != current:
            out.append("DEPT %s TOTAL %s" % (current, dollars(dept_total)))
            dept_total = 0
        current = dept

        out.append("%s %s %s %s" % (dept, name, hours_text, dollars(pay)))
        dept_total += pay
        grand_total += pay

    if current is not None:
        out.append("DEPT %s TOTAL %s" % (current, dollars(dept_total)))
    out.append("GRAND TOTAL %s" % dollars(grand_total))
    print("\n".join(out))


main()
