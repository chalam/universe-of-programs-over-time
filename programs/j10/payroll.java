import java.io.*;
import java.util.StringTokenizer;

public class Payroll {
    static String pad(String s, int width) {
        while (s.length() < width) {
            s = " " + s;
        }
        return s;
    }

    static String dollars(int cents) {
        int c = cents % 100;
        return pad(cents / 100 + (c < 10 ? ".0" : ".") + c, 10);
    }

    public static void main(String args[]) throws IOException {
        DataInputStream in = new DataInputStream(System.in);
        int count = Integer.parseInt(in.readLine().trim());
        String lastDept = null;
        int deptTotal = 0;
        int grandTotal = 0;
        for (int i = 0; i < count; i++) {
            StringTokenizer card = new StringTokenizer(in.readLine());
            String dept = card.nextToken();
            String name = card.nextToken();
            int hours = Integer.parseInt(card.nextToken());
            int rate = Integer.parseInt(card.nextToken());
            if (lastDept != null && !dept.equals(lastDept)) {
                System.out.println("DEPT " + lastDept + " TOTAL " + dollars(deptTotal));
                deptTotal = 0;
            }
            lastDept = dept;
            int gross = hours * rate + Math.max(hours - 40, 0) * rate / 2;
            deptTotal += gross;
            grandTotal += gross;
            System.out.println(dept + pad(name, 11) + pad("" + hours, 4) + " " + dollars(gross));
        }
        System.out.println("DEPT " + lastDept + " TOTAL " + dollars(deptTotal));
        System.out.println("GRAND TOTAL " + dollars(grandTotal));
    }
}
