import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

public class Queens {
    private static final int SIZE = 8;
    private final List<List<Integer>> solutions = new ArrayList<>();

    private void place(List<Integer> columns) {
        if (columns.size() == SIZE) {
            solutions.add(columns);
            return;
        }
        for (int column = 1; column <= SIZE; column++) {
            if (isSafe(columns, column)) {
                var extended = new ArrayList<>(columns);
                extended.add(column);
                place(extended);
            }
        }
    }

    private static boolean isSafe(List<Integer> columns, int column) {
        for (int row = 0; row < columns.size(); row++) {
            int distance = Math.abs(columns.get(row) - column);
            if (distance == 0 || distance == columns.size() - row) return false;
        }
        return true;
    }

    public static void main(String[] args) {
        var queens = new Queens();
        queens.place(List.of());
        System.out.println(queens.solutions.get(0).stream()
            .map(String::valueOf).collect(Collectors.joining(" ")));
        System.out.println(queens.solutions.size() + " SOLUTIONS");
    }
}
