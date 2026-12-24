import java.io.*;

public class Sort {
    static void sort(int a[]) {
        for (int i = 1; i < a.length; i++) {
            int x = a[i];
            int j = i - 1;
            while (j >= 0 && a[j] > x) {
                a[j + 1] = a[j];
                j--;
            }
            a[j + 1] = x;
        }
    }

    public static void main(String args[]) throws IOException {
        DataInputStream in = new DataInputStream(System.in);
        int a[] = new int[Integer.parseInt(in.readLine().trim())];
        for (int i = 0; i < a.length; i++) {
            a[i] = Integer.parseInt(in.readLine().trim());
        }
        sort(a);
        for (int i = 0; i < a.length; i++) {
            System.out.println(a[i]);
        }
    }
}
