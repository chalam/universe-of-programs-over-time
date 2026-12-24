import java.util.Scanner;

public class Linear {
    /** Returns the solution, or null if the matrix is singular. */
    static double[] solve(double[][] a) {
        int n = a.length;
        for (int k = 0; k < n; k++) {
            int pivot = k;
            for (int i = k + 1; i < n; i++) {
                if (Math.abs(a[i][k]) > Math.abs(a[pivot][k])) pivot = i;
            }
            if (Math.abs(a[pivot][k]) < 1e-4) return null;
            var row = a[k];
            a[k] = a[pivot];
            a[pivot] = row;
            for (int i = k + 1; i < n; i++) {
                double factor = a[i][k] / a[k][k];
                for (int j = k; j <= n; j++) {
                    a[i][j] -= factor * a[k][j];
                }
            }
        }
        var x = new double[n];
        for (int i = n - 1; i >= 0; i--) {
            x[i] = a[i][n];
            for (int j = i + 1; j < n; j++) {
                x[i] -= a[i][j] * x[j];
            }
            x[i] /= a[i][i];
        }
        return x;
    }

    public static void main(String[] args) {
        var in = new Scanner(System.in);
        int n = in.nextInt();
        var a = new double[n][n + 1];
        for (var row : a) {
            for (int j = 0; j <= n; j++) {
                row[j] = in.nextDouble();
            }
        }
        var x = solve(a);
        if (x == null) {
            System.out.println("SINGULAR");
            return;
        }
        for (int i = 0; i < n; i++) {
            System.out.printf("X %d = %.3f%n", i + 1, x[i]);
        }
    }
}
