import javax.swing.*;
import java.awt.*;

public class GUI extends JFrame {

    JTextArea textArea;
    JButton startButton;
    JButton stopButton;

    public GUI() {

        setTitle("Desktop Voice Assistant");
        setSize(500, 400);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        textArea = new JTextArea();
        SpeechToText stt = new SpeechToText();
        String command = stt.listen();
        textArea.append("You said: " + command + "\n");

        startButton = new JButton("Start");
        stopButton = new JButton("Stop");
        startButton.addActionListener(e->{
            String msg="Hello, I am your Desktop Voice Assistant";
            textArea.append(msg + "\n");
            TextToSpeech.speak(msg);
        });

        JPanel panel = new JPanel();

        panel.add(startButton);
        panel.add(stopButton);

        add(new JScrollPane(textArea), BorderLayout.CENTER);
        add(panel, BorderLayout.SOUTH);

        setVisible(true);
    }
}