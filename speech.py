import speech_recognition as sr
import datetime

# Function to recognize speech and process commands
def speech_to_text():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("🎤 Say something...")
        recognizer.adjust_for_ambient_noise(source)  # Reduce background noise
        audio = recognizer.listen(source)  # Listen for user speech

        try:
            # Convert speech to text
            text = recognizer.recognize_google(audio)
            print("📝 You said:", text)
            save_to_file(text)  # Save text to file
            chatbot_response(text)  # Process chatbot response

        except sr.UnknownValueError:
            print("❌ Could not understand the audio.")
        except sr.RequestError:
            print("⚠️ Could not request results, check your internet connection.")

# Function to save recognized speech to a file
def save_to_file(text):
    filename = "speech_transcriptions.txt"
    with open(filename, "a") as file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} - {text}\n")
    print(f"✅ Transcription saved to {filename}")

# Simple chatbot function
def chatbot_response(text):
    responses = {
        "hello": "Hi there! How can I assist you?",
        "how are you": "I'm just a program, but I'm doing great! How about you?",
        "what is your name": "I'm your friendly speech-to-text assistant!",
        "bye": "Goodbye! Have a great day!"
    }

    # Convert text to lowercase and check for a response
    text_lower = text.lower()
    for key in responses:
        if key in text_lower:
            print("Chatbot:", responses[key])
            return
    print("Chatbot: I'm not sure how to respond to that.")

# Run the program
if __name__ == "__main__":
    speech_to_text()