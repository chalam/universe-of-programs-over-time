#define MAX 1000

char comp[MAX+1];	/* 1 if composite */

main()
{
	int n, i, j;

	scanf("%d", &n);
	for (i = 2; i <= n; i++)
		if (!comp[i]) {
			printf("%d\n", i);
			for (j = 2*i; j <= n; j += i)
				comp[j] = 1;
		}
}
