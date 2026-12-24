import java.io.*;
import java.util.*;

class Word {
    String text;
    int count = 1;

    Word(String text) {
        this.text = text;
    }

    boolean precedes(Word other) {
        if (count != other.count) {
            return count > other.count;
        }
        return text.compareTo(other.text) < 0;
    }
}

public class Words {
    static void sort(Vector words) {
        for (int i = 1; i < words.size(); i++) {
            Word w = (Word) words.elementAt(i);
            int j = i - 1;
            while (j >= 0 && w.precedes((Word) words.elementAt(j))) {
                words.setElementAt(words.elementAt(j), j + 1);
                j--;
            }
            words.setElementAt(w, j + 1);
        }
    }

    public static void main(String args[]) throws IOException {
        DataInputStream in = new DataInputStream(System.in);
        Hashtable table = new Hashtable();
        Vector words = new Vector();
        int count = Integer.parseInt(in.readLine().trim());
        for (int i = 0; i < count; i++) {
            StringTokenizer line = new StringTokenizer(in.readLine());
            while (line.hasMoreTokens()) {
                String text = line.nextToken();
                Word w = (Word) table.get(text);
                if (w == null) {
                    w = new Word(text);
                    table.put(text, w);
                    words.addElement(w);
                } else {
                    w.count++;
                }
            }
        }
        sort(words);
        for (int i = 0; i < words.size(); i++) {
            Word w = (Word) words.elementAt(i);
            System.out.println(w.text + " " + w.count);
        }
    }
}
