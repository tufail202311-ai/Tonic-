import subprocess
from datetime import datetime
from difflib import get_close_matches

APPS = {
    "whatsapp": "com.whatsapp",
    "whatsapp business": "com.whatsapp.w4b",
    "youtube": "com.google.android.youtube",
    "facebook": "com.facebook.katana",
    "messenger": "com.facebook.orca",
    "instagram": "com.instagram.android",
    "tiktok": "com.zhiliaoapp.musically",
    "camera": "com.android.camera",
    "gallery": "com.google.android.apps.photos",
    "google": "com.google.android.googlequicksearchbox",
    "chrome": "com.android.chrome",
    "gmail": "com.google.android.gm",
    "maps": "com.google.android.apps.maps",
    "play store": "com.android.vending",
    "settings": "com.android.settings",
    "phone": "com.android.dialer",
    "contacts": "com.android.contacts",
    "messages": "com.google.android.apps.messaging",
    "calculator": "com.google.android.calculator",
    "files": "com.google.android.documentsui",
    "clock": "com.google.android.deskclock",
    "calendar": "com.google.android.calendar",
    "termux": "com.termux",
    "termux api": "com.termux.api",
    "mx player": "com.mxtech.videoplayer.ad",
    "chatgpt": "com.openai.chatgpt",
    "deepseek": "com.deepseek.chat",
    "pubg": "com.tencent.ig",
    "easypaisa": "pk.com.telenor.phoenix",
    "jazzcash": "com.techlogix.mobilinkcustomer",
    "vidmate": "com.nemo.vidmate"
}
def open_app(package):
    subprocess.run([
        "am",
        "start",
        "-n",
        package
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def close_app(package):
    subprocess.run([
        "am",
        "force-stop",
        package
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def find_app(command):
    command = command.lower()

    for app in APPS:
        if app in command:
            return app

    words = command.split()

    for word in words:
        match = get_close_matches(word, APPS.keys(), n=1, cutoff=0.6)
        if match:
            return match[0]

    return None


def execute(command):

    command = command.lower().strip()

    if "time" in command:
        return datetime.now().strftime("Current time is %I:%M %p")

    if "date" in command:
        return datetime.now().strftime("%d %B %Y")

    app = find_app(command)

    if app:

        if any(x in command for x in [
            "close",
            "band",
            "band karo"
        ]):
            close_app(APPS[app])
            return f"Closing {app.title()}"

        if any(x in command for x in [
            "open",
            "kholo",
            "open karo"
        ]):
            open_app(APPS[app])
            return f"Opening {app.title()}"

    return None
