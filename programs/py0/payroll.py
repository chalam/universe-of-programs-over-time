import string

def dollars(cents):
	return string.rjust(`cents / 100`, 7) + '.' + string.zfill(cents % 100, 2)

last = ''
total = 0
grand = 0
for i in range(string.atoi(string.strip(raw_input()))):
	[dept, name, hours, rate] = string.split(raw_input())
	if dept <> last:
		if last: print 'DEPT', last, 'TOTAL', dollars(total)
		last = dept
		total = 0
	h = string.atoi(hours)
	r = string.atoi(rate)
	gross = h * r
	if h > 40: gross = gross + (h - 40) * r / 2
	total = total + gross
	grand = grand + gross
	print dept, string.ljust(name, 10), string.rjust(hours, 3), dollars(gross)
print 'DEPT', last, 'TOTAL', dollars(total)
print 'GRAND TOTAL', dollars(grand)
