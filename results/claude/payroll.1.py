import sys
from fractions import Fraction


def dollars(cents):
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return "%s%d.%02d" % (sign, cents // 100, cents % 100)


def gross_pay(hours, rate):
    """Gross pay in whole cents, rounded half up."""
    pay = hours * rate
    if hours > 40:
        pay += (hours - 40) * rate / 2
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
        hours_text = fields[-2]
        pay = gross_pay(Fraction(hours_text), Fraction(fields[-1]))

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
