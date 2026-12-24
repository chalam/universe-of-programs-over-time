import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

public class Payroll {
    record Employee(int dept, String name, int hours, int rate) {
        double gross() {
            return (hours + Math.max(hours - 40, 0) / 2.0) * rate / 100;
        }
    }

    static double total(List<Employee> employees) {
        return employees.stream().mapToDouble(Employee::gross).sum();
    }

    public static void main(String[] args) {
        var in = new Scanner(System.in);
        int count = in.nextInt();
        var employees = new ArrayList<Employee>();
        for (int i = 0; i < count; i++) {
            employees.add(new Employee(in.nextInt(), in.next(), in.nextInt(), in.nextInt()));
        }
        for (int dept : employees.stream().map(Employee::dept).distinct().toList()) {
            var group = employees.stream().filter(e -> e.dept() == dept).toList();
            for (var e : group) {
                System.out.printf("%d %-10s %3d %10.2f%n", dept, e.name(), e.hours(), e.gross());
            }
            System.out.printf("DEPT %d TOTAL %10.2f%n", dept, total(group));
        }
        System.out.printf("GRAND TOTAL %10.2f%n", total(employees));
    }
}
