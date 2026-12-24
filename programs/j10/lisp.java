import java.io.*;
import java.util.*;

// Atoms are Strings and Integers; the empty list is the String "NIL".
class Pair {
    Object car, cdr;

    Pair(Object car, Object cdr) {
        this.car = car;
        this.cdr = cdr;
    }

    public String toString() {
        StringBuffer s = new StringBuffer("(" + car);
        Object rest = cdr;
        while (rest instanceof Pair) {
            s.append(" " + ((Pair) rest).car);
            rest = ((Pair) rest).cdr;
        }
        if (!rest.equals("NIL")) {
            s.append(" . " + rest);
        }
        return s + ")";
    }
}

class Reader {
    StringTokenizer tokens;
    String token;

    Reader(String line) {
        tokens = new StringTokenizer(line, "(). ", true);
        next();
    }

    void next() {
        do {
            token = tokens.hasMoreTokens() ? tokens.nextToken() : "";
        } while (token.equals(" "));
    }

    Object read() {
        String t = token;
        next();
        if (t.equals("(")) {
            return readRest();
        }
        try {
            return new Integer(t);
        } catch (NumberFormatException e) {
            return t;
        }
    }

    Object readRest() {
        if (token.equals(")")) {
            next();
            return "NIL";
        }
        if (token.equals(".")) {
            next();
            Object tail = read();
            next();
            return tail;
        }
        Object head = read();
        return new Pair(head, readRest());
    }
}

public class Lisp {
    Hashtable globals = new Hashtable();

    static Object car(Object x) {
        return ((Pair) x).car;
    }

    static Object cdr(Object x) {
        return ((Pair) x).cdr;
    }

    static int number(Object x) {
        return ((Integer) x).intValue();
    }

    static Object truth(boolean condition) {
        return condition ? "T" : "NIL";
    }

    Object eval(Object x, Object env) {
        if (x instanceof Integer) {
            return x;
        }
        if (x instanceof String) {
            return lookup(x, env);
        }
        Object f = car(x);
        if (f.equals("QUOTE")) {
            return car(cdr(x));
        }
        if (f.equals("LAMBDA")) {
            return x;
        }
        if (f.equals("DEFINE")) {
            Object name = car(cdr(x));
            globals.put(name, eval(car(cdr(cdr(x))), env));
            return name;
        }
        if (f.equals("COND")) {
            return evalCond(cdr(x), env);
        }
        return apply(eval(f, env), evalList(cdr(x), env), env);
    }

    Object lookup(Object name, Object env) {
        while (env instanceof Pair) {
            if (car(car(env)).equals(name)) {
                return cdr(car(env));
            }
            env = cdr(env);
        }
        Object value = globals.get(name);
        return value == null ? name : value;
    }

    Object evalCond(Object clauses, Object env) {
        while (clauses instanceof Pair) {
            Object clause = car(clauses);
            if (!eval(car(clause), env).equals("NIL")) {
                return eval(car(cdr(clause)), env);
            }
            clauses = cdr(clauses);
        }
        return "NIL";
    }

    Object evalList(Object x, Object env) {
        if (x.equals("NIL")) {
            return x;
        }
        Object first = eval(car(x), env);
        return new Pair(first, evalList(cdr(x), env));
    }

    Object apply(Object f, Object args, Object env) {
        if (f instanceof String) {
            return callBuiltin((String) f, args);
        }
        Object names = car(cdr(f));
        while (names instanceof Pair) {
            env = new Pair(new Pair(car(names), car(args)), env);
            names = cdr(names);
            args = cdr(args);
        }
        return eval(car(cdr(cdr(f))), env);
    }

    Object callBuiltin(String f, Object args) {
        Object x = car(args);
        if (f.equals("CAR")) {
            return car(x);
        }
        if (f.equals("CDR")) {
            return cdr(x);
        }
        if (f.equals("ATOM")) {
            return truth(!(x instanceof Pair));
        }
        Object y = car(cdr(args));
        if (f.equals("CONS")) {
            return new Pair(x, y);
        }
        if (f.equals("EQ")) {
            return truth(x.equals(y));
        }
        if (f.equals("PLUS")) {
            return new Integer(number(x) + number(y));
        }
        if (f.equals("DIFFERENCE")) {
            return new Integer(number(x) - number(y));
        }
        if (f.equals("TIMES")) {
            return new Integer(number(x) * number(y));
        }
        return truth(number(x) < number(y));
    }

    public static void main(String args[]) throws IOException {
        DataInputStream in = new DataInputStream(System.in);
        Lisp lisp = new Lisp();
        int count = Integer.parseInt(in.readLine().trim());
        for (int i = 0; i < count; i++) {
            Object x = new Reader(in.readLine()).read();
            System.out.println(lisp.eval(x, "NIL"));
        }
    }
}
