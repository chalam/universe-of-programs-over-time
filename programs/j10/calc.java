import java.io.*;

class SyntaxError extends Exception {
}

public class Calc {
    int variables[] = new int[26];
    String text;
    int position;

    char peek() {
        while (position < text.length() && text.charAt(position) == ' ') {
            position++;
        }
        return position < text.length() ? text.charAt(position) : '\0';
    }

    boolean accept(char wanted) {
        if (peek() != wanted) {
            return false;
        }
        position++;
        return true;
    }

    static boolean isLetter(char c) {
        return c >= 'A' && c <= 'Z';
    }

    int expression() throws SyntaxError {
        int value = term();
        while (true) {
            if (accept('+')) {
                value += term();
            } else if (accept('-')) {
                value -= term();
            } else {
                return value;
            }
        }
    }

    int term() throws SyntaxError {
        int value = factor();
        while (true) {
            if (accept('*')) {
                value *= factor();
            } else if (accept('/')) {
                value /= factor();
            } else {
                return value;
            }
        }
    }

    int factor() throws SyntaxError {
        if (accept('-')) {
            return -factor();
        }
        if (accept('(')) {
            int value = expression();
            if (!accept(')')) {
                throw new SyntaxError();
            }
            return value;
        }
        char c = peek();
        if (isLetter(c)) {
            position++;
            return variables[c - 'A'];
        }
        if (!Character.isDigit(c)) {
            throw new SyntaxError();
        }
        int value = 0;
        while (position < text.length() && Character.isDigit(text.charAt(position))) {
            value = 10 * value + Character.digit(text.charAt(position), 10);
            position++;
        }
        return value;
    }

    void statement(String line) throws SyntaxError {
        text = line;
        position = 0;
        char target = peek();
        position++;
        if (!isLetter(target) || !accept('=')) {
            target = '\0';
            position = 0;
        }
        int value = expression();
        if (peek() != '\0') {
            throw new SyntaxError();
        }
        if (target == '\0') {
            System.out.println(value);
        } else {
            variables[target - 'A'] = value;
        }
    }

    public static void main(String args[]) throws IOException {
        DataInputStream in = new DataInputStream(System.in);
        Calc calc = new Calc();
        int count = Integer.parseInt(in.readLine().trim());
        for (int i = 0; i < count; i++) {
            String line = in.readLine();
            try {
                calc.statement(line);
            } catch (SyntaxError e) {
                System.out.println("ERROR");
            } catch (ArithmeticException e) {
                System.out.println("ERROR");
            }
        }
    }
}
