from voice import speak, listen, stop_speaking
from ai import ask_ai
from commands import execute
import re

GREEN = "\033[92m"
WHITE = "\033[97m"
PURPLE = "\033[95m"
RESET = "\033[0m"


def clean_text(text):
    text = re.sub(r'[*#_$`~|]+', '', text)
    text = re.sub(r'\[|\]|\(|\)|\{|\}', '', text)
    text = re.sub(r'https?://\S+', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def main():
    speak("Hello sir! How can I help you?")

    sleep_mode = False

    while True:
        print(f"{PURPLE}Listening...{RESET}")

        user = listen()

        if not user:
            continue

        user = user.strip().lower()

        # Sleep Mode
        if sleep_mode:
            if "tonic" in user:
                sleep_mode = False
                speak("Yes sir, I am awake.")
            else:
                continue

        print(f"{GREEN}You: {user}{RESET}")

        # Sleep Commands
        sleep_words = [
            "sleep",
            "go to sleep",
            "go sleep",
            "sleep mode",
            "so jao",
            "sojao",
            "tonic sleep",
            "sleep tonic"
        ]

        if any(word in user for word in sleep_words):
            speak("Going to sleep. Say Tonic to wake me.")
            sleep_mode = True
            continue

        # Exit
        if user in ["exit", "quit", "bye", "goodbye"]:
            speak("Goodbye!")
            break

        # Execute Commands
        result = execute(user)

        if result:
            print(f"{WHITE}Tonic: {result}{RESET}")
            speak(result)
        else:
            reply = ask_ai(user)
            clean_reply = clean_text(reply)

            print(f"{WHITE}Tonic: {clean_reply}{RESET}")
            speak(clean_reply)


if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        stop_speaking()
        print("\nExiting Tonic...")
