import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;
import java.util.stream.Stream;

public class Editor {
    private final Scanner in = new Scanner(System.in);
    private List<String> lines = List.of();
    private List<String> previous = null;

    private static void check(boolean condition) {
        if (!condition) throw new IllegalArgumentException();
    }

    private void checkRange(int first, int last) {
        check(1 <= first && first <= last && last <= lines.size());
    }

    private void change(List<String> newLines) {
        previous = lines;
        lines = newLines;
    }

    private void show(int number) {
        System.out.println(number + " " + lines.get(number - 1));
    }

    private void append(int after) {
        var text = new ArrayList<String>();
        for (var line = in.nextLine(); !line.equals("."); line = in.nextLine()) {
            text.add(line);
        }
        check(0 <= after && after <= lines.size());
        var changed = new ArrayList<>(lines);
        changed.addAll(after, text);
        change(changed);
    }

    private void delete(int first, int last) {
        checkRange(first, last);
        var changed = new ArrayList<>(lines);
        changed.subList(first - 1, last).clear();
        change(changed);
    }

    private void move(int first, int last, int target) {
        checkRange(first, last);
        check(0 <= target && target < first || last <= target && target <= lines.size());
        var changed = new ArrayList<>(lines);
        changed.subList(first - 1, last).clear();
        int position = target < first ? target : target - (last - first + 1);
        changed.addAll(position, lines.subList(first - 1, last));
        change(changed);
    }

    private void substitute(int number, String oldText, String newText) {
        checkRange(number, number);
        var line = lines.get(number - 1);
        int position = line.indexOf(oldText);
        check(position >= 0);
        var changed = new ArrayList<>(lines);
        changed.set(number - 1, line.substring(0, position) + newText
            + line.substring(position + oldText.length()));
        change(changed);
    }

    private void print(int first, int last) {
        checkRange(first, last);
        for (int number = first; number <= last; number++) show(number);
    }

    private void find(String text) {
        for (int number = 1; number <= lines.size(); number++) {
            if (lines.get(number - 1).contains(text)) show(number);
        }
    }

    private void undo() {
        check(previous != null);
        change(previous);
    }

    private void execute(String command) {
        var pattern = command.split("/", -1);
        var n = Stream.of(pattern[0].split(" ")).skip(1).mapToInt(Integer::parseInt).toArray();
        switch (command.charAt(0)) {
            case 'A' -> append(n[0]);
            case 'D' -> delete(n[0], n[1]);
            case 'M' -> move(n[0], n[1], n[2]);
            case 'S' -> substitute(n[0], pattern[1], pattern[2]);
            case 'P' -> print(n[0], n[1]);
            case 'F' -> find(pattern[1]);
            case 'U' -> undo();
            default -> check(false);
        }
    }

    public static void main(String[] args) {
        var editor = new Editor();
        for (var c = editor.in.nextLine(); !c.equals("Q"); c = editor.in.nextLine()) {
            try {
                editor.execute(c);
            } catch (RuntimeException e) {
                System.out.println("?");
            }
        }
    }
}
