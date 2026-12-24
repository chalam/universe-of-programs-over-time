#include <stdio.h>

#define	MAXLINES	100
#define	MAXLEN	80

char	*line[MAXLINES+1];	/* the text, line[1] to line[last] */
char	*new[2*MAXLINES+1];	/* text being built by a command */
char	*old[MAXLINES+1];	/* text before the last change */
int	last, nnew, nold;
int	canundo;
char	*save(), *match(), *field();

main()
{
	char cmd[MAXLEN];

	while (gets(cmd) != NULL && cmd[0] != 'Q')
		if (command(cmd) == 0)
			printf("?\n");
}

command(s)	/* returns 0 if the command is in error */
char *s;
{
	int m, n, k;

	m = n = k = 0;
	sscanf(s+1, "%d %d %d", &m, &n, &k);
	switch (*s) {
	case 'A':
		return(append(m));
	case 'D':
		return(delete(m, n));
	case 'M':
		return(move(m, n, k));
	case 'S':
		return(subst(m, s));
	case 'P':
		return(print(m, n));
	case 'F':
		return(find(s));
	case 'U':
		return(undo());
	}
	return(0);
}

range(m, n)
{
	return(1 <= m && m <= n && n <= last);
}

copy(m, n)	/* copy lines m to n to the new text */
{
	while (m <= n)
		new[++nnew] = line[m++];
}

change()	/* the new text replaces the current text */
{
	register int i;

	for (i = 1; i <= last; i++)
		old[i] = line[i];
	nold = last;
	for (i = 1; i <= nnew; i++)
		line[i] = new[i];
	last = nnew;
	canundo = 1;
	return(1);
}

append(k)
{
	char buf[MAXLEN];

	nnew = 0;
	copy(1, k <= last ? k : 0);
	while (gets(buf) != NULL && strcmp(buf, ".") != 0)
		if (nnew < MAXLINES)
			new[++nnew] = save(buf);
	if (k < 0 || k > last)
		return(0);
	copy(k+1, last);
	return(change());
}

delete(m, n)
{
	if (!range(m, n))
		return(0);
	nnew = 0;
	copy(1, m-1);
	copy(n+1, last);
	return(change());
}

move(m, n, k)
{
	if (!range(m, n) || k < 0 || k > last || m <= k && k < n)
		return(0);
	nnew = 0;
	if (k < m) {
		copy(1, k);
		copy(m, n);
		copy(k+1, m-1);
		copy(n+1, last);
	} else {
		copy(1, m-1);
		copy(n+1, k);
		copy(m, n);
		copy(k+1, last);
	}
	return(change());
}

subst(n, s)
char *s;
{
	char from[MAXLEN], to[MAXLEN], buf[2*MAXLEN];
	register char *p;

	s = field(s, from);
	field(s, to);
	if (!range(n, n) || (p = match(line[n], from)) == NULL)
		return(0);
	nnew = 0;
	copy(1, n-1);
	strcpy(buf, line[n]);
	strcpy(buf + (p - line[n]), to);
	strcat(buf, p + strlen(from));
	new[++nnew] = save(buf);
	copy(n+1, last);
	return(change());
}

char *field(s, t)	/* copy text between slashes to t, return end */
register char *s, *t;
{
	while (*s && *s++ != '/')
		;
	while (*s && *s != '/')
		*t++ = *s++;
	*t = '\0';
	return(s);
}

print(m, n)
{
	if (!range(m, n))
		return(0);
	for (; m <= n; m++)
		printf("%d %s\n", m, line[m]);
	return(1);
}

find(s)
char *s;
{
	char text[MAXLEN];
	register int i;

	field(s, text);
	for (i = 1; i <= last; i++)
		if (match(line[i], text) != NULL)
			print(i, i);
	return(1);
}

undo()
{
	if (!canundo)
		return(0);
	for (nnew = 0; nnew < nold; nnew++)
		new[nnew+1] = old[nnew+1];
	return(change());
}

char *match(s, t)	/* find t in s */
register char *s, *t;
{
	for (; *s; s++)
		if (strncmp(s, t, strlen(t)) == 0)
			return(s);
	return(NULL);
}

char *save(s)
char *s;
{
	register char *p;
	char *malloc();

	if ((p = malloc(strlen(s)+1)) == NULL) {
		printf("out of memory\n");
		exit(1);
	}
	strcpy(p, s);
	return(p);
}
