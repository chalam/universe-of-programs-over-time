import java.util.HashMap;
import java.util.Map;
import java.util.Scanner;

public class Calc {
    private final Map<Character, Integer> variables = new HashMap<>();
    private String text;
    private int position;

    private char peek() {
        return position < text.length() ? text.charAt(position) : '\0';
    }

    private boolean accept(char wanted) {
        if (peek() != wanted) return false;
        position++;
        skipBlanks();
        return true;
    }

    private void skipBlanks() {
        while (peek() == ' ') position++;
    }

    private int expression() {
        int value = term();
        while (true) {
            if (accept('+')) value += term();
            else if (accept('-')) value -= term();
            else return value;
        }
    }

    private int term() {
        int value = factor();
        while (true) {
            if (accept('*')) value *= factor();
            else if (accept('/')) value /= factor();
            else return value;
        }
    }

    private int factor() {
        if (accept('-')) return -factor();
        if (accept('(')) {
            int value = expression();
            if (!accept(')')) throw new IllegalArgumentException("missing )");
            return value;
        }
        if (Character.isLetter(peek())) return variables.getOrDefault(letter(), 0);
        int start = position;
        while (Character.isDigit(peek())) position++;
        int value = Integer.parseInt(text.substring(start, position));
        skipBlanks();
        return value;
    }

    private char letter() {
        char letter = text.charAt(position++);
        skipBlanks();
        return letter;
    }

    private void statement(String line) {
        text = line;
        position = 0;
        skipBlanks();
        Character target = null;
        if (line.matches("\\s*[A-Z]\\s*=.*")) {
            target = letter();
            accept('=');
        }
        int value = expression();
        if (position < text.length()) throw new IllegalArgumentException("syntax");
        if (target == null) System.out.println(value);
        else variables.put(target, value);
    }

    public static void main(String[] args) {
        var in = new Scanner(System.in);
        var calc = new Calc();
        int count = Integer.parseInt(in.nextLine().trim());
        for (int i = 0; i < count; i++) {
            try {
                calc.statement(in.nextLine());
            } catch (ArithmeticException | IllegalArgumentException e) {
                System.out.println("ERROR");
            }
        }
    }
}
