import subprocess
import time

tts_process = None


def speak(text):
    global tts_process

    try:
        tts_process = subprocess.Popen(
            ["termux-tts-speak", str(text)]
        )

        tts_process.wait()

    except KeyboardInterrupt:
        if tts_process:
            try:
                tts_process.kill()
            except:
                pass
        raise

    except Exception as e:
        print("Speak Error:", e)


def stop_speaking():
    global tts_process

    if tts_process:
        try:
            tts_process.kill()
        except:
            pass


def listen():
    while True:
        try:
            result = subprocess.run(
                ["termux-speech-to-text"],
                capture_output=True,
                text=True
            )

            text = result.stdout.strip()

            if not text:
                time.sleep(0.3)
                continue

            text = " ".join(text.split())

            return text.lower()

        except KeyboardInterrupt:
            raise

        except Exception as e:
            print("Voice Error:", e)
            time.sleep(1)
