#include <stdio.h>
#include <ctype.h>
#include <setjmp.h>

long	var[26];
char	line[80];
char	*lp;		/* next character of line */
jmp_buf	restart;
long	expr(), term(), factor();

main()
{
	int n;

	gets(line);
	n = atoi(line);
	while (n-- > 0) {
		gets(line);
		lp = line;
		if (setjmp(restart) == 0)
			statement();
		else
			printf("ERROR\n");
	}
}

error()
{
	longjmp(restart, 1);
}

peek()
{
	while (*lp == ' ')
		lp++;
	return(*lp);
}

accept(c)
{
	if (peek() != c)
		return(0);
	lp++;
	return(1);
}

statement()
{
	int target;
	long value;

	target = 0;
	if (isupper(peek())) {
		target = *lp++;
		if (!accept('=')) {
			target = 0;
			lp = line;
		}
	}
	value = expr();
	if (peek() != '\0')
		error();
	if (target)
		var[target-'A'] = value;
	else
		printf("%ld\n", value);
}

long expr()
{
	long value;

	value = term();
	for (;;)
		if (accept('+'))
			value += term();
		else if (accept('-'))
			value -= term();
		else
			return(value);
}

long term()
{
	long value, divisor;

	value = factor();
	for (;;)
		if (accept('*'))
			value *= factor();
		else if (accept('/')) {
			if ((divisor = factor()) == 0)
				error();
			value /= divisor;
		} else
			return(value);
}

long factor()
{
	long value;

	if (accept('-'))
		return(-factor());
	if (accept('(')) {
		value = expr();
		if (!accept(')'))
			error();
		return(value);
	}
	if (isupper(peek()))
		return(var[*lp++ - 'A']);
	if (!isdigit(*lp))
		error();
	for (value = 0; isdigit(*lp); lp++)
		value = 10*value + *lp - '0';
	return(value);
}
