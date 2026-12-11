import java.util.*;

public class Main {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        // Example:
        // int n = sc.nextInt();
        // String s = sc.next();
        // double d = sc.nextDouble();

        // Your solution logic here
        
        int t = sc.nextInt();
        
        for (int i=0; i < t; i++) {
            int teams = sc.nextInt();
            System.out.println(2*teams-2);
        }

        sc.close();
    }
}