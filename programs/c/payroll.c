long total, grand;

main()
{
	int n, dept, last, hours, rate;
	char name[11];
	long gross;

	last = 0;
	scanf("%d", &n);
	while (n-- > 0) {
		scanf("%d %s %d %d", &dept, name, &hours, &rate);
		if (last && dept != last)
			endept(last);
		last = dept;
		gross = (long)hours * rate;
		if (hours > 40)
			gross += (long)(hours-40) * rate / 2;
		total += gross;
		printf("%3d %-10s %3d", dept, name, hours);
		money(gross);
	}
	endept(last);
	printf("GRAND TOTAL");
	money(grand);
}

endept(dept)
{
	printf("DEPT %3d TOTAL", dept);
	money(total);
	grand += total;
	total = 0;
}

money(cents)
long cents;
{
	printf(" %7ld.%02ld\n", cents/100, cents%100);
}
