import java.util.*;

public class StudyMateApp {

    // Store study notes (simulating PDF extraction)
    private static List<String> studyNotes = new ArrayList<>();

    // Load some default notes
    private static void loadNotes() {
        studyNotes.add("RAG stands for Retrieval Augmented Generation. It improves AI answers by combining retrieved text with a language model.");
        studyNotes.add("StudyMate can process PDF files, extract text, and split it into chunks for better search and question answering.");
        studyNotes.add("Students can prepare for exams using StudyMate by asking natural language questions and receiving clear explanations.");
        studyNotes.add("Future features may include OCR for scanned documents, diagram understanding, multilingual support, and cloud deployment.");
    }

    // Simple keyword-based answer retrieval
    private static String findAnswer(String question) {
        String bestAnswer = "Sorry, I don’t know the answer to that yet.";
        int bestScore = 0;

        for (String note : studyNotes) {
            int score = 0;
            for (String word : question.toLowerCase().split(" ")) {
                if (note.toLowerCase().contains(word)) {
                    score++;
                }
            }
            if (score > bestScore) {
                bestScore = score;
                bestAnswer = note;
            }
        }
        return bestAnswer;
    }

    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        loadNotes();

        System.out.println("📘 Welcome to StudyMate!");
        System.out.println("Ask me questions about RAG, PDFs, exams, or improvements.");
        System.out.println("Type 'exit' to quit.");

        while (true) {
            System.out.print("\nYou: ");
            String question = scanner.nextLine();

            if (question.equalsIgnoreCase("exit")) {
                System.out.println("👋 Goodbye! Happy studying!");
                break;
            }

            String answer = findAnswer(question);
            System.out.println("StudyMate: " + answer);
        }

        scanner.close();
    }
}