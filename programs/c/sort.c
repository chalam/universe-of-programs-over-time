#define MAX 100

long v[MAX];

cmp(a, b)
long *a, *b;
{
	return(*a < *b ? -1 : *a > *b);
}

main()
{
	int n, i;

	scanf("%d", &n);
	for (i = 0; i < n; i++)
		scanf("%ld", &v[i]);
	qsort((char *) v, n, sizeof(v[0]), cmp);
	for (i = 0; i < n; i++)
		printf("%ld\n", v[i]);
}
