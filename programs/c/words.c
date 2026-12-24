#include <stdio.h>

#define	MAXWORDS	100
#define	MAXLEN	12

struct word {
	char	text[MAXLEN+1];
	int	count;
} words[MAXWORDS];
int	nwords;

compare(a, b)
struct word *a, *b;
{
	if (a->count != b->count)
		return(b->count - a->count);
	return(strcmp(a->text, b->text));
}

enter(s)
char *s;
{
	register struct word *w;

	for (w = words; w < &words[nwords]; w++)
		if (strcmp(w->text, s) == 0) {
			w->count++;
			return;
		}
	strcpy(w->text, s);
	w->count = 1;
	nwords++;
}

main()
{
	char s[MAXLEN+1];
	register struct word *w;

	scanf("%*d");
	while (scanf("%s", s) != EOF)
		enter(s);
	qsort((char *)words, nwords, sizeof(words[0]), compare);
	for (w = words; w < &words[nwords]; w++)
		printf("%s %d\n", w->text, w->count);
}
