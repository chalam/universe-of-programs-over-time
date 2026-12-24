import java.io.*;

public class Primes {
    public static void main(String args[]) throws IOException {
        DataInputStream in = new DataInputStream(System.in);
        int n = Integer.parseInt(in.readLine().trim());
        boolean composite[] = new boolean[n + 1];
        for (int i = 2; i <= n; i++) {
            if (!composite[i]) {
                System.out.println(i);
                for (int j = 2 * i; j <= n; j += i) {
                    composite[j] = true;
                }
            }
        }
    }
}
