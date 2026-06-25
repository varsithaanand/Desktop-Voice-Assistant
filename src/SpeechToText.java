import edu.cmu.sphinx.api.Configuration;
import edu.cmu.sphinx.api.LiveSpeechRecognizer;

public class SpeechToText {

    private LiveSpeechRecognizer recognizer;

    public SpeechToText() {
        try {
            Configuration config = new Configuration();

            config.setAcousticModelPath(
                "resource:/edu/cmu/sphinx/models/en-us/en-us");
            config.setDictionaryPath(
                "resource:/edu/cmu/sphinx/models/en-us/cmudict-en-us.dict");
            config.setLanguageModelPath(
                "resource:/edu/cmu/sphinx/models/en-us/en-us.lm.bin");

            recognizer = new LiveSpeechRecognizer(config);

        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    public String listen() {
        try {
            recognizer.startRecognition(true);

            System.out.println("Listening... Speak now");

            String result =
                recognizer.getResult().getHypothesis();

            recognizer.stopRecognition();

            return result;

        } catch (Exception e) {
            e.printStackTrace();
            return "";
        }
    }
}