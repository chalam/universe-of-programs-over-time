import java.util.Arrays;
import java.util.Scanner;

public class Sort {
    public static void main(String[] args) {
        var in = new Scanner(System.in);
        var numbers = new int[in.nextInt()];
        for (int i = 0; i < numbers.length; i++) {
            numbers[i] = in.nextInt();
        }
        Arrays.sort(numbers);
        for (int x : numbers) {
            System.out.println(x);
        }
    }
}
