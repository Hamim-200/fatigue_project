import java.io.*;
import java.util.*;

// Node class for Huffman Tree
class Node {
    char ch;
    int freq;
    Node left, right;

    Node(char ch, int freq) {
        this.ch = ch;
        this.freq = freq;
    }

    Node(char ch, int freq, Node left, Node right) {
        this.ch = ch;
        this.freq = freq;
        this.left = left;
        this.right = right;
    }
}

public class HuffmanCoding {

    
    private static final Map<Character, Integer> freqMap = new HashMap<>();
    static {
        String letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
        int[] relFreq = {
            82,15,28,43,127,22,20,61,70,2,8,40,24,67,
            75,19,1,60,63,91,28,10,23,1,20,1
        }; 
        for (int i = 0; i < letters.length(); i++) {
            freqMap.put(letters.charAt(i), relFreq[i]);
        }
    }

    
    private static Node buildTree() {
        PriorityQueue<Node> pq = new PriorityQueue<>(Comparator.comparingInt(n -> n.freq));
        for (Map.Entry<Character, Integer> entry : freqMap.entrySet()) {
            pq.add(new Node(entry.getKey(), entry.getValue()));
        }
        while (pq.size() > 1) {
            Node left = pq.poll();
            Node right = pq.poll();
            pq.add(new Node('\0', left.freq + right.freq, left, right));
        }
        return pq.poll();
    }

    
    private static void generateCodes(Node root, String code, Map<Character, String> huffmanCode) {
        if (root == null) return;
        if (root.left == null && root.right == null) {
            huffmanCode.put(root.ch, code);
        }
        generateCodes(root.left, code + "0", huffmanCode);
        generateCodes(root.right, code + "1", huffmanCode);
    }

   
    private static void encode(String inputFile, String outputFile, Map<Character, String> huffmanCode) throws IOException {
        BufferedReader br = new BufferedReader(new FileReader(inputFile));
        String text = br.readLine();
        br.close();

        StringBuilder encoded = new StringBuilder();
        for (char c : text.toCharArray()) {
            encoded.append(huffmanCode.get(c));
        }

        BufferedWriter bw = new BufferedWriter(new FileWriter(outputFile));
        bw.write(encoded.toString());
        bw.close();
    }

    private static void decode(String inputFile, String outputFile, Node root) throws IOException {
        BufferedReader br = new BufferedReader(new FileReader(inputFile));
        String encoded = br.readLine();
        br.close();

        StringBuilder decoded = new StringBuilder();
        Node current = root;
        for (char bit : encoded.toCharArray()) {
            current = (bit == '0') ? current.left : current.right;
            if (current.left == null && current