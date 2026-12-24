from itertools import groupby

employees = [input().split() for _ in range(int(input()))]
grand_total = 0
for dept, group in groupby(employees, key=lambda e: e[0]):
    dept_total = 0
    for _, name, hours, rate in group:
        hours, rate = int(hours), int(rate)
        gross = (hours + min(max(hours - 30, 0), 10) / 2) * rate / 100
        dept_total += gross
        print("{0} {1:10} {2:3} {3:10.2f}".format(dept, name, hours, gross))
    print("DEPT {0} TOTAL {1:10.2f}".format(dept, dept_total))
    grand_total += dept_total
print("GRAND TOTAL {0:10.2f}".format(grand_total))
