import java.io.*;
import java.util.*;

class EditError extends Exception {
}

public class Editor {
    DataInputStream in = new DataInputStream(System.in);
    Vector lines = new Vector();
    Vector previous = null;

    static void check(boolean condition) throws EditError {
        if (!condition) {
            throw new EditError();
        }
    }

    void checkRange(int first, int last) throws EditError {
        check(1 <= first && first <= last && last <= lines.size());
    }

    void change(Vector newLines) {
        previous = lines;
        lines = newLines;
    }

    void show(int number) {
        System.out.println(number + " " + lines.elementAt(number - 1));
    }

    void append(int after) throws IOException, EditError {
        Vector changed = (Vector) lines.clone();
        boolean valid = 0 <= after && after <= lines.size();
        String line = in.readLine();
        while (!line.equals(".")) {
            if (valid) {
                changed.insertElementAt(line, after++);
            }
            line = in.readLine();
        }
        check(valid);
        change(changed);
    }

    void delete(int first, int last) throws EditError {
        checkRange(first, last);
        Vector changed = (Vector) lines.clone();
        for (int i = first; i <= last; i++) {
            changed.removeElementAt(first - 1);
        }
        change(changed);
    }

    void move(int first, int last, int target) throws EditError {
        checkRange(first, last);
        check(0 <= target && target <= lines.size());
        check(target < first || target >= last);
        Vector changed = (Vector) lines.clone();
        for (int i = first; i <= last; i++) {
            if (target < first) {
                Object line = changed.elementAt(i - 1);
                changed.removeElementAt(i - 1);
                changed.insertElementAt(line, target + i - first);
            } else {
                Object line = changed.elementAt(first - 1);
                changed.removeElementAt(first - 1);
                changed.insertElementAt(line, target - 1);
            }
        }
        change(changed);
    }

    void substitute(int number, String oldText, String newText) throws EditError {
        checkRange(number, number);
        String line = (String) lines.elementAt(number - 1);
        int start = line.indexOf(oldText);
        check(start >= 0);
        Vector changed = (Vector) lines.clone();
        changed.setElementAt(line.substring(0, start) + newText
            + line.substring(start + oldText.length()), number - 1);
        change(changed);
    }

    void print(int first, int last) throws EditError {
        checkRange(first, last);
        for (int number = first; number <= last; number++) {
            show(number);
        }
    }

    void find(String text) {
        for (int number = 1; number <= lines.size(); number++) {
            if (((String) lines.elementAt(number - 1)).indexOf(text) >= 0) {
                show(number);
            }
        }
    }

    void undo() throws EditError {
        check(previous != null);
        change(previous);
    }

    static int nextInt(StringTokenizer args) {
        return Integer.parseInt(args.nextToken());
    }

    static String field(String command, int n) {
        int start = 0;
        for (int i = 0; i < n; i++) {
            start = command.indexOf('/', start) + 1;
        }
        return command.substring(start, command.indexOf('/', start));
    }

    void execute(String command) throws IOException, EditError {
        StringTokenizer args = new StringTokenizer(command.substring(1));
        switch (command.charAt(0)) {
        case 'A':
            append(nextInt(args));
            break;
        case 'D':
            delete(nextInt(args), nextInt(args));
            break;
        case 'M':
            move(nextInt(args), nextInt(args), nextInt(args));
            break;
        case 'S':
            substitute(nextInt(args), field(command, 1), field(command, 2));
            break;
        case 'P':
            print(nextInt(args), nextInt(args));
            break;
        case 'F':
            find(field(command, 1));
            break;
        case 'U':
            undo();
            break;
        default:
            check(false);
        }
    }

    public static void main(String args[]) throws IOException {
        Editor editor = new Editor();
        String command = editor.in.readLine();
        while (!command.equals("Q")) {
            try {
                editor.execute(command);
            } catch (EditError e) {
                System.out.println("?");
            }
            command = editor.in.readLine();
        }
    }
}
