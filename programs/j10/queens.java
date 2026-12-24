public class Queens {
    static final int SIZE = 8;
    int columns[] = new int[SIZE];
    int solutions = 0;

    void place(int row) {
        if (row == SIZE) {
            if (solutions == 0) {
                print();
            }
            solutions++;
            return;
        }
        for (int column = 1; column <= SIZE; column++) {
            if (isSafe(row, column)) {
                columns[row] = column;
                place(row + 1);
            }
        }
    }

    boolean isSafe(int row, int column) {
        for (int r = 0; r < row; r++) {
            int distance = Math.abs(columns[r] - column);
            if (distance == 0 || distance == row - r) {
                return false;
            }
        }
        return true;
    }

    void print() {
        for (int r = 0; r < SIZE; r++) {
            System.out.print(columns[r] + " ");
        }
        System.out.println();
    }

    public static void main(String args[]) {
        Queens queens = new Queens();
        queens.place(0);
        System.out.println(queens.solutions + " SOLUTIONS");
    }
}
