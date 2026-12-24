import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Deque;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Scanner;
import java.util.function.Function;

public class Lisp {
    // Atoms are Strings and Integers; NIL is the String "NIL".
    record Pair(Object car, Object cdr) {}

    private static final String NIL = "NIL";

    private static final Map<String, Function<List<Object>, Object>> FUNCTIONS = Map.of(
        "CAR", a -> car(a.get(0)),
        "CDR", a -> cdr(a.get(0)),
        "CONS", a -> new Pair(a.get(0), a.get(1)),
        "ATOM", a -> truth(!(a.get(0) instanceof Pair)),
        "EQ", a -> truth(a.get(0).equals(a.get(1))),
        "PLUS", a -> number(a.get(0)) + number(a.get(1)),
        "DIFFERENCE", a -> number(a.get(0)) - number(a.get(1)),
        "TIMES", a -> number(a.get(0)) * number(a.get(1)),
        "LESSP", a -> truth(number(a.get(0)) < number(a.get(1))));

    private final Map<String, Object> definitions = new HashMap<>();

    private static Object car(Object x) {
        return ((Pair) x).car();
    }

    private static Object cdr(Object x) {
        return ((Pair) x).cdr();
    }

    private static int number(Object x) {
        return (Integer) x;
    }

    private static String truth(boolean condition) {
        return condition ? "T" : NIL;
    }

    private static List<Object> items(Object x) {
        var items = new ArrayList<>();
        for (; x instanceof Pair p; x = p.cdr()) items.add(p.car());
        return items;
    }

    private static Object read(Deque<String> tokens) {
        var token = tokens.pop();
        if (token.equals("(")) return readRest(tokens);
        return token.matches("-?\\d+") ? (Object) Integer.valueOf(token) : token;
    }

    private static Object readRest(Deque<String> tokens) {
        if (tokens.peek().equals(")")) {
            tokens.pop();
            return NIL;
        }
        if (tokens.peek().equals(".")) {
            tokens.pop();
            var tail = read(tokens);
            tokens.pop();
            return tail;
        }
        var head = read(tokens);
        return new Pair(head, readRest(tokens));
    }

    private static String show(Object x) {
        if (!(x instanceof Pair)) return x.toString();
        var parts = new ArrayList<String>();
        for (; x instanceof Pair p; x = p.cdr()) parts.add(show(p.car()));
        if (!x.equals(NIL)) {
            parts.add(".");
            parts.add(x.toString());
        }
        return "(" + String.join(" ", parts) + ")";
    }

    private Object evaluate(Object x, Map<String, Object> env) {
        if (x instanceof String s) return env.getOrDefault(s, definitions.getOrDefault(s, s));
        if (!(x instanceof Pair form)) return x;
        var args = items(form.cdr());
        if (form.car() instanceof String s) {
            switch (s) {
                case "QUOTE":
                    return args.get(0);
                case "LAMBDA":
                    return x;
                case "DEFINE":
                    definitions.put((String) args.get(0), evaluate(args.get(1), env));
                    return args.get(0);
                case "COND":
                    for (var clause : args) {
                        if (!evaluate(car(clause), env).equals(NIL)) {
                            return evaluate(car(cdr(clause)), env);
                        }
                    }
                    return NIL;
                default:
            }
        }
        var values = args.stream().map(a -> evaluate(a, env)).toList();
        return apply(evaluate(form.car(), env), values, env);
    }

    private Object apply(Object f, List<Object> args, Map<String, Object> env) {
        if (f instanceof String name) return FUNCTIONS.get(name).apply(args);
        var lambda = items(f);
        var parameters = items(lambda.get(1));
        var inner = new HashMap<>(env);
        for (int i = 0; i < parameters.size(); i++) {
            inner.put((String) parameters.get(i), args.get(i));
        }
        return evaluate(lambda.get(2), inner);
    }

    public static void main(String[] args) {
        var in = new Scanner(System.in);
        var lisp = new Lisp();
        int count = Integer.parseInt(in.nextLine().trim());
        for (int i = 0; i < count; i++) {
            var spaced = in.nextLine().replaceAll("([().])", " $1 ").trim();
            var tokens = new ArrayDeque<>(Arrays.asList(spaced.split("\\s+")));
            System.out.println(show(lisp.evaluate(read(tokens), Map.of())));
        }
    }
}
