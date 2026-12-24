import sys
from fractions import Fraction


def gross_cents(hours, rate):
    """Gross pay in whole cents, rounded half up."""
    overtime = max(hours - 40, Fraction(0))
    regular = hours - overtime
    pay = regular * rate + overtime * rate * Fraction(3, 2)
    return (2 * pay.numerator + pay.denominator) // (2 * pay.denominator)


def dollars(cents):
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    return f"{sign}{cents // 100}.{cents % 100:02d}"


def main():
    lines = [line.split() for line in sys.stdin if line.strip()]
    count = int(lines[0][0]) if lines else 0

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
            out.append(f"DEPT {current} TOTAL {dollars(dept_total)}")
            dept_total = 0
        current = dept

        out.append(f"{dept} {name} {hours_text} {dollars(pay)}")
        dept_total += pay
        grand_total += pay

    if current is not None:
        out.append(f"DEPT {current} TOTAL {dollars(dept_total)}")
    out.append(f"GRAND TOTAL {dollars(grand_total)}")

    print("\n".join(out))


main()
