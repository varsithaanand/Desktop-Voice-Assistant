public class Main {

    public static void main(String[] args) {

        SpeechToText stt = new SpeechToText();

        String command = stt.listen();

        System.out.println("You said: " + command);
    }
}