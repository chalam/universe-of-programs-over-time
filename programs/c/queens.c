#define	SIZE	8

int	col[SIZE+1];	/* column of the queen in each row */
int	count;

main()
{
	place(1);
	printf("%d SOLUTIONS\n", count);
}

place(row)
{
	register int c;

	if (row > SIZE) {
		if (count++ == 0)
			print();
		return;
	}
	for (c = 1; c <= SIZE; c++)
		if (safe(row, c)) {
			col[row] = c;
			place(row+1);
		}
}

safe(row, c)
{
	register int r;

	for (r = 1; r < row; r++)
		if (col[r] == c || abs(col[r]-c) == row-r)
			return(0);
	return(1);
}

print()
{
	register int r;

	for (r = 1; r <= SIZE; r++)
		printf("%d ", col[r]);
	printf("\n");
}
