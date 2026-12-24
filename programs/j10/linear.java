import java.io.*;

public class Linear {
    /** Returns the solution, or null if the matrix is singular. */
    static double[] solve(double a[][]) {
        int n = a.length;
        for (int k = 0; k < n; k++) {
            int pivot = k;
            for (int i = k + 1; i < n; i++) {
                if (Math.abs(a[i][k]) > Math.abs(a[pivot][k])) {
                    pivot = i;
                }
            }
            if (Math.abs(a[pivot][k]) < 1e-4) {
                return null;
            }
            double row[] = a[k];
            a[k] = a[pivot];
            a[pivot] = row;
            for (int i = k + 1; i < n; i++) {
                double factor = a[i][k] / a[k][k];
                for (int j = k; j <= n; j++) {
                    a[i][j] -= factor * a[k][j];
                }
            }
        }
        double x[] = new double[n];
        for (int i = n - 1; i >= 0; i--) {
            x[i] = a[i][n];
            for (int j = i + 1; j < n; j++) {
                x[i] -= a[i][j] * x[j];
            }
            x[i] /= a[i][i];
        }
        return x;
    }

    static String fixed(double x) {
        long n = Math.round(Math.abs(x) * 1000);
        String fraction = String.valueOf(1000 + n % 1000).substring(1);
        return (x < 0 && n > 0 ? "-" : "") + n / 1000 + "." + fraction;
    }

    public static void main(String args[]) throws IOException {
        DataInputStream in = new DataInputStream(System.in);
        int n = Integer.parseInt(in.readLine().trim());
        double a[][] = new double[n][n + 1];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j <= n; j++) {
                a[i][j] = Double.valueOf(in.readLine().trim()).doubleValue();
            }
        }
        double x[] = solve(a);
        if (x == null) {
            System.out.println("SINGULAR");
            return;
        }
        for (int i = 0; i < n; i++) {
            System.out.println("X " + (i + 1) + " = " + fixed(x[i]));
        }
    }
}
