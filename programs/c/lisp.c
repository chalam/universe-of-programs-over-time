#include <stdio.h>
#include <ctype.h>

#define	SYMBOL	0
#define	NUMBER	1
#define	PAIR	2

typedef struct cell {
	int	type;
	struct cell *car;	/* symbol: global value */
	struct cell *cdr;	/* symbol: next symbol */
	long	num;
	char	name[7];
} *CELL;

CELL	symbols;	/* list of all symbols */
CELL	nil, t, quote, cond, lambda, define;
CELL	car, cdr, cons, atom, eq, plus, difference, times, lessp;
char	line[80];
char	*lp;

char	*malloc();
long	atol();
CELL	new(), pair(), number(), symbol(), rdexpr(), rdlist();
CELL	eval(), evcond(), evlist(), bind(), apply();

#define	truth(x)	((x) ? t : nil)
#define	second(x)	((x)->cdr->car)

main()
{
	int n;

	init();
	gets(line);
	n = atoi(line);
	while (n-- > 0) {
		gets(line);
		lp = line;
		print(eval(rdexpr(), nil));
		putchar('\n');
	}
}

init()
{
	nil = symbol("NIL");
	t = symbol("T");
	quote = symbol("QUOTE");
	cond = symbol("COND");
	lambda = symbol("LAMBDA");
	define = symbol("DEFINE");
	car = symbol("CAR");
	cdr = symbol("CDR");
	cons = symbol("CONS");
	atom = symbol("ATOM");
	eq = symbol("EQ");
	plus = symbol("PLUS");
	difference = symbol("DIFFERENCE");
	times = symbol("TIMES");
	lessp = symbol("LESSP");
}

CELL new(type)
{
	register CELL p;

	p = (CELL) malloc(sizeof(struct cell));
	if (p == NULL) {
		printf("out of memory\n");
		exit(1);
	}
	p->type = type;
	return(p);
}

CELL pair(a, d)
CELL a, d;
{
	register CELL p;

	p = new(PAIR);
	p->car = a;
	p->cdr = d;
	return(p);
}

CELL number(n)
long n;
{
	register CELL p;

	p = new(NUMBER);
	p->num = n;
	return(p);
}

CELL symbol(s)
char *s;
{
	register CELL p;

	for (p = symbols; p != NULL; p = p->cdr)
		if (strncmp(p->name, s, 6) == 0)
			return(p);
	p = new(SYMBOL);
	strncpy(p->name, s, 6);
	p->name[6] = '\0';
	p->car = p;		/* evaluates to itself */
	p->cdr = symbols;
	symbols = p;
	return(p);
}

peek()
{
	while (*lp == ' ')
		lp++;
	return(*lp);
}

CELL rdexpr()
{
	char word[80];
	register char *w;

	if (peek() == '(') {
		lp++;
		return(rdlist());
	}
	for (w = word; *lp && *lp != ' ' && *lp != '(' && *lp != ')'; )
		*w++ = *lp++;
	*w = '\0';
	if (isdigit(word[0]) || word[0] == '-' && isdigit(word[1]))
		return(number(atol(word)));
	return(symbol(word));
}

CELL rdlist()
{
	register CELL a;

	if (peek() == ')') {
		lp++;
		return(nil);
	}
	if (*lp == '.') {
		lp++;
		a = rdexpr();
		peek();
		lp++;		/* closing parenthesis */
		return(a);
	}
	a = rdexpr();
	return(pair(a, rdlist()));
}

print(x)
register CELL x;
{
	if (x->type == SYMBOL)
		printf("%s", x->name);
	else if (x->type == NUMBER)
		printf("%ld", x->num);
	else {
		putchar('(');
		print(x->car);
		while ((x = x->cdr)->type == PAIR) {
			putchar(' ');
			print(x->car);
		}
		if (x != nil) {
			printf(" . ");
			print(x);
		}
		putchar(')');
	}
}

CELL eval(x, env)
register CELL x;
CELL env;
{
	register CELL f;

	if (x->type == NUMBER)
		return(x);
	if (x->type == SYMBOL) {
		for (; env != nil; env = env->cdr)
			if (env->car->car == x)
				return(env->car->cdr);
		return(x->car);
	}
	f = x->car;
	if (f == quote)
		return(second(x));
	if (f == lambda)
		return(x);
	if (f == define) {
		second(x)->car = eval(second(x->cdr), env);
		return(second(x));
	}
	if (f == cond)
		return(evcond(x->cdr, env));
	return(apply(eval(f, env), evlist(x->cdr, env), env));
}

CELL evcond(x, env)
register CELL x;
CELL env;
{
	for (; x != nil; x = x->cdr)
		if (eval(x->car->car, env) != nil)
			return(eval(second(x->car), env));
	return(nil);
}

CELL evlist(x, env)
register CELL x;
CELL env;
{
	register CELL a;

	if (x == nil)
		return(nil);
	a = eval(x->car, env);
	return(pair(a, evlist(x->cdr, env)));
}

CELL bind(names, args, env)
register CELL names, args;
CELL env;
{
	for (; names != nil; names = names->cdr, args = args->cdr)
		env = pair(pair(names->car, args->car), env);
	return(env);
}

CELL apply(f, args, env)
register CELL f, args;
CELL env;
{
	register CELL x, y;

	if (f->type == PAIR)
		return(eval(second(f->cdr), bind(second(f), args, env)));
	x = args->car;
	if (f == car)
		return(x->car);
	if (f == cdr)
		return(x->cdr);
	if (f == atom)
		return(truth(x->type != PAIR));
	y = second(args);
	if (f == cons)
		return(pair(x, y));
	if (f == eq)
		return(truth(x == y || x->type == NUMBER
			&& y->type == NUMBER && x->num == y->num));
	if (f == plus)
		return(number(x->num + y->num));
	if (f == difference)
		return(number(x->num - y->num));
	if (f == times)
		return(number(x->num * y->num));
	if (f == lessp)
		return(truth(x->num < y->num));
	return(nil);
}
