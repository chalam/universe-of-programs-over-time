#define	MAX	10

double	a[MAX][MAX+1];
int	n;
double	fabs();

main()
{
	register int i, j;

	scanf("%d", &n);
	for (i = 0; i < n; i++)
		for (j = 0; j <= n; j++)
			scanf("%lf", &a[i][j]);
	if (solve() == 0) {
		printf("SINGULAR\n");
		return;
	}
	for (i = 0; i < n; i++)
		printf("X %d = %.3f\n", i+1, a[i][n]);
}

solve()		/* leaves the solution in the last column */
{
	register int i, j, k;
	double factor;

	for (k = 0; k < n; k++) {
		pivot(k);
		if (fabs(a[k][k]) < 1e-4)
			return(0);
		for (i = k+1; i < n; i++) {
			factor = a[i][k] / a[k][k];
			for (j = k; j <= n; j++)
				a[i][j] -= factor * a[k][j];
		}
	}
	for (i = n-1; i >= 0; i--) {
		for (j = i+1; j < n; j++)
			a[i][n] -= a[i][j] * a[j][n];
		a[i][n] /= a[i][i];
	}
	return(1);
}

pivot(k)	/* bring the largest element of column k to row k */
{
	register int i, j, p;
	double t;

	p = k;
	for (i = k+1; i < n; i++)
		if (fabs(a[i][k]) > fabs(a[p][k]))
			p = i;
	for (j = 0; j <= n; j++) {
		t = a[k][j];
		a[k][j] = a[p][j];
		a[p][j] = t;
	}
}
