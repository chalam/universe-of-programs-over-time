import sys
from fractions import Fraction


def dollars(cents):
    return "%d.%02d" % (cents // 100, cents % 100)


def gross_pay(hours, rate):
    """Gross pay in whole cents, rounded half up."""
    overtime = max(hours - 40, Fraction(0))
    pay = hours * rate + overtime * rate / 2
    return (2 * pay.numerator + pay.denominator) // (2 * pay.denominator)


def main():
    lines = [ln.split() for ln in sys.stdin if ln.strip()]
    count = int(lines[0][0]) if lines else 0

    out = []
    current = None
    dept_total = 0
    grand_total = 0

    for fields in lines[1:count + 1]:
        dept = fields[0]
        name = " ".join(fields[1:-2])
        hours = fields[-2]
        rate = fields[-1]

        if current is not None and dept != current:
            out.append("DEPT %s TOTAL %s" % (current, dollars(dept_total)))
            dept_total = 0
        current = dept

        pay = gross_pay(Fraction(hours), Fraction(rate))
        dept_total += pay
        grand_total += pay
        out.append("%s %s %s %s" % (dept, name, hours, dollars(pay)))

    if current is not None:
        out.append("DEPT %s TOTAL %s" % (current, dollars(dept_total)))
    out.append("GRAND TOTAL %s" % dollars(grand_total))
    print("\n".join(out))


main()
