import java.util.Scanner;

public class Primes {
    public static void main(String[] args) {
        int n = new Scanner(System.in).nextInt();
        var composite = new boolean[n + 1];
        for (int i = 2; i <= n; i++) {
            if (composite[i]) continue;
            System.out.println(i);
            for (int j = 2 * i; j <= n; j += i) {
                composite[j] = true;
            }
        }
    }
}
