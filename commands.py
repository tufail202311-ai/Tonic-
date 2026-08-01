from rapidfuzz import fuzz
import subprocess
from datetime import datetime


def open_app(package, activity):
    subprocess.run([
        "am",
        "start",
        "-n",
        f"{package}/{activity}"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def close_app(package):
    subprocess.run([
        "am",
        "force-stop",
        package
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def match_command(command, phrases, score=75):
    command = command.lower().strip()

    for phrase in phrases:
        if fuzz.ratio(command, phrase) >= score:
            return True

    return False

def execute(command):

    command = command.lower().strip()

    # ---------------- TIME ----------------

    if any(x in command for x in [
        "time",
        "what time is it",
        "current time",
        "time batao",
        "time kya hai"
    ]):
        return datetime.now().strftime("Current time is %I:%M %p")

    # ---------------- DATE ----------------

    elif any(x in command for x in [
        "date",
        "today date",
        "current date",
        "date batao",
        "aaj ki date"
    ]):
        return datetime.now().strftime("%d %B %Y")

    # ---------------- WHATSAPP ----------------

    elif match_command(command, [
        "open whatsapp",
        "whatsapp kholo",
        "whatsapp open karo",
        "whatsapp ko kholo",
        "zara whatsapp kholo",
        "please open whatsapp"
    ]):
        open_app("com.whatsapp", ".Main")
        return "Opening WhatsApp"

    elif any(x in command for x in [
        "close whatsapp",
        "whatsapp close",
        "whatsapp band karo"
    ]):
        close_app("com.whatsapp")
        return "Closing WhatsApp"

    # ---------------- WHATSAPP BUSINESS ----------------

    elif any(x in command for x in [
        "open whatsapp business",
        "whatsapp business kholo",
        "business whatsapp kholo",
        "wa business kholo"
    ]):
        open_app("com.whatsapp.w4b", "com.whatsapp.HomeActivity")
        return "Opening WhatsApp Business"

    elif any(x in command for x in [
        "close whatsapp business",
        "whatsapp business band karo",
        "wa business band karo"
    ]):
        close_app("com.whatsapp.w4b")
        return "Closing WhatsApp Business"

    # ---------------- FACEBOOK ----------------

    elif any(x in command for x in [
        "open facebook",
        "facebook kholo",
        "facebook open karo"
    ]):
        open_app("com.facebook.katana", ".LoginActivity")
        return "Opening Facebook"

    elif any(x in command for x in [
        "close facebook",
        "facebook band karo"
    ]):
        close_app("com.facebook.katana")
        return "Closing Facebook"

    # ---------------- MESSENGER ----------------

    elif any(x in command for x in [
        "open messenger",
        "messenger kholo",
        "messenger open karo"
    ]):
        open_app("com.facebook.orca", "com.facebook.orca.auth.StartScreenActivity")
        return "Opening Messenger"

    elif any(x in command for x in [
        "close messenger",
        "messenger band karo"
    ]):
        close_app("com.facebook.orca")
        return "Closing Messenger"

    # ---------------- YOUTUBE ----------------

    elif any(x in command for x in [
        "open youtube",
        "youtube kholo",
        "youtube open karo"
    ]):
        open_app("com.google.android.youtube", "com.google.android.youtube.HomeActivity")
        return "Opening YouTube"

    elif any(x in command for x in [
        "close youtube",
        "youtube band karo"
    ]):
        close_app("com.google.android.youtube")
        return "Closing YouTube"

    # ---------------- CHROME ----------------

    elif any(x in command for x in [
        "open chrome",
        "chrome kholo",
        "chrome open karo",
        "google chrome kholo"
    ]):
        open_app("com.android.chrome", "com.google.android.apps.chrome.Main")
        return "Opening Chrome"

    elif any(x in command for x in [
        "close chrome",
        "chrome band karo"
    ]):
        close_app("com.android.chrome")
        return "Closing Chrome"

    # ---------------- CAMERA ----------------

    elif any(x in command for x in [
        "open camera",
        "camera kholo",
        "camera open karo"
    ]):
        open_app("com.android.camera", ".Camera")
        return "Opening Camera"

    elif any(x in command for x in [
        "close camera",
        "camera band karo"
    ]):
        close_app("com.android.camera")
        return "Closing Camera"

    # ---------------- GALLERY ----------------

    elif any(x in command for x in [
        "open gallery",
        "gallery kholo",
        "gallery open karo"
    ]):
        open_app("com.google.android.apps.photos", ".home.HomeActivity")
        return "Opening Gallery"

    # ---------------- GOOGLE ----------------

    elif any(x in command for x in [
        "open google",
        "google kholo"
    ]):
        open_app(
    "com.google.android.googlequicksearchbox",
    "com.google.android.googlequicksearchbox.SearchActivity"
)
        return "Opening Google"

    # ---------------- PLAY STORE ----------------

    elif any(x in command for x in [
        "open play store",
        "play store kholo"
    ]):
        open_app("com.android.vending", "com.google.android.finsky.activities.MainActivity")
        return "Opening Play Store"

    # ---------------- SETTINGS ----------------

    elif any(x in command for x in [
        "open settings",
        "settings kholo",
        "settings open karo"
    ]):
        open_app(
    "com.android.settings",
    "com.android.settings.Settings"
)
        return "Opening Settings"

    # ---------------- PHONE ----------------

    elif any(x in command for x in [
        "open phone",
        "phone kholo",
        "dialer kholo"
    ]):
        open_app(
    "com.google.android.dialer",
    "com.android.dialer.main.impl.MainActivity"
)
        return "Opening Phone"

    # ---------------- CONTACTS ----------------

    elif any(x in command for x in [
        "open contacts",
        "contacts kholo"
    ]):
        open_app(
    "com.android.contacts",
    "com.android.contacts.activities.PeopleActivity"
)
        return "Opening Contacts"

    # ---------------- MESSAGES ----------------

    elif any(x in command for x in [
        "open messages",
        "messages kholo",
        "sms kholo"
    ]):
        open_app(
    "com.google.android.apps.messaging",
    "com.google.android.apps.messaging.ui.ConversationListActivity"
)
        return "Opening Messages"

    # ---------------- CALCULATOR ----------------

    elif any(x in command for x in [
        "open calculator",
        "calculator kholo"
    ]):
        open_app(
    "com.google.android.calculator",
    "com.android.calculator2.Calculator"
)
        return "Opening Calculator"

    # ---------------- FILES ----------------

    elif any(x in command for x in [
        "open files",
        "files kholo",
        "file manager kholo"
    ]):
        open_app(
    "com.google.android.documentsui",
    "com.android.documentsui.files.FilesActivity"
)
        return "Opening Files"

    # ---------------- CLOCK ----------------

    elif any(x in command for x in [
        "open clock",
        "clock kholo"
    ]):
        open_app(
    "com.google.android.deskclock",
    "com.android.deskclock.DeskClock"
)
        return "Opening Clock"

    # ---------------- CALENDAR ----------------

    elif any(x in command for x in [
        "open calendar",
        "calendar kholo"
    ]):
        open_app(
    "com.google.android.calendar",
    "com.android.calendar.AllInOneActivity"
)
        return "Opening Calendar"
    # ---------------- PUBG MOBILE ----------------

    elif any(x in command for x in [
        "open pubg",
        "pubg kholo",
        "pubg open karo",
        "open pubg mobile",
        "pubg mobile kholo"
    ]):
        open_app("com.tencent.ig", "com.epicgames.ue4.SplashActivity")
        return "Opening PUBG Mobile"

    elif any(x in command for x in [
        "close pubg",
        "pubg band karo",
        "close pubg mobile"
    ]):
        close_app("com.tencent.ig")
        return "Closing PUBG Mobile"

    # ---------------- CHATGPT ----------------

    elif any(x in command for x in [
        "open chatgpt",
        "chatgpt kholo",
        "chat gpt kholo"
    ]):
        open_app("com.openai.chatgpt", ".MainActivity")
        return "Opening ChatGPT"

    # ---------------- DEEPSEEK ----------------

    elif any(x in command for x in [
        "open deepseek",
        "deepseek kholo"
    ]):
        open_app("com.deepseek.chat", ".MainActivity")
        return "Opening DeepSeek"

    # ---------------- EASYPAISA ----------------

    elif any(x in command for x in [
        "open easypaisa",
        "easypaisa kholo"
    ]):
        open_app("pk.com.telenor.phoenix", ".MainActivity")
        return "Opening Easypaisa"

    # ---------------- JAZZCASH ----------------

    elif any(x in command for x in [
        "open jazzcash",
        "jazzcash kholo",
        "jazz cash kholo"
    ]):
        open_app("com.techlogix.mobilinkcustomer", ".MainActivity")
        return "Opening JazzCash"

    # ---------------- GMAIL ----------------

    elif any(x in command for x in [
        "open gmail",
        "gmail kholo"
    ]):
        open_app("com.google.android.gm", "com.google.android.gm.ConversationListActivityGmail")
        return "Opening Gmail"

    # ---------------- GOOGLE MAPS ----------------

    elif any(x in command for x in [
        "open maps",
        "maps kholo",
        "google maps kholo"
    ]):
        open_app("com.google.android.apps.maps", "com.google.android.maps.MapsActivity")
        return "Opening Google Maps"

    # ---------------- MX PLAYER ----------------

    elif any(x in command for x in [
        "open mx player",
        "mx player kholo"
    ]):
        open_app(
    "com.mxtech.videoplayer.ad",
    "com.mxtech.videoplayer.ad.ActivityScreen"
)
        return "Opening MX Player"
    # ---------------- TERMUX ----------------

    elif any(x in command for x in [
        "open termux",
        "termux kholo"
    ]):
        open_app(
    "com.termux",
    "com.termux.app.TermuxActivity"
)
        return "Opening Termux"

    # ---------------- TERMUX API ----------------

    elif any(x in command for x in [
        "open termux api",
        "termux api kholo"
    ]):
        open_app(
    "com.termux.api",
    "com.termux.api.TermuxApiActivity"
)
        return "Opening Termux API"

    # ---------------- GOOGLE DRIVE ----------------

    elif any(x in command for x in [
        "open drive",
        "google drive kholo"
    ]):
        open_app("com.google.android.apps.docs", "com.google.android.apps.docs.app.NewMainProxyActivity")
        return "Opening Google Drive"

    # ---------------- GOOGLE MEET ----------------

    elif any(x in command for x in [
        "open meet",
        "google meet kholo"
    ]):
        open_app("com.google.android.apps.tachyon", "com.google.android.apps.tachyon.MainActivity")
        return "Opening Google Meet"

    # ---------------- MICROSOFT WORD ----------------

    elif any(x in command for x in [
        "open word",
        "word kholo",
        "microsoft word kholo"
    ]):
        open_app("com.microsoft.office.word", "com.microsoft.office.apphost.LaunchActivity")
        return "Opening Microsoft Word"

    # ---------------- MICROSOFT EXCEL ----------------

    elif any(x in command for x in [
        "open excel",
        "excel kholo",
        "microsoft excel kholo"
    ]):
        open_app("com.microsoft.office.excel", "com.microsoft.office.apphost.LaunchActivity")
        return "Opening Microsoft Excel"

    # ---------------- NOTES ----------------

    elif any(x in command for x in [
        "open notes",
        "notes kholo"
    ]):
        open_app("com.google.android.keep", ".activities.BrowseActivity")
        return "Opening Notes"

    # ---------------- AI GALLERY ----------------

    elif any(x in command for x in [
        "open ai gallery",
        "ai gallery kholo"
    ]):
        open_app(
    "com.transsion.gallery",
    "com.transsion.gallery.MainActivity"
)
        return "Opening AI Gallery"

    # ---------------- WALLET ----------------

    elif any(x in command for x in [
        "open wallet",
        "wallet kholo"
    ]):
        open_app("com.google.android.apps.walletnfcrel", ".HomeActivity")
        return "Opening Wallet"

    # ---------------- VIDMATE ----------------

    elif any(x in command for x in [
        "open vidmate",
        "vidmate kholo",
        "vidmate ko kolo"
    ]):
        open_app(
    "com.nemo.vidmate",
    "com.nemo.vidmate.MainActivity"
)
        return "Opening VidMate"

    # ---------------- TIKTOK ----------------

    elif any(x in command for x in [
        "open tiktok",
        "tiktok kholo",
        "tik tok kholo"
    ]):
        open_app("com.zhiliaoapp.musically", ".MainActivity")
        return "Opening TikTok"

    # ---------------- INSTAGRAM ----------------

    elif any(x in command for x in [
        "open instagram",
        "instagram kholo"
    ]):
        open_app("com.instagram.android", ".activity.MainTabActivity")
        return "Opening Instagram"

    # ---------------- CALL NUMBER ----------------

    elif command.startswith("call "):
        number = command.replace("call ", "").strip()

        subprocess.run([
            "am",
            "start",
            "-a",
            "android.intent.action.CALL",
            "-d",
            f"tel:{number}"
        ])

        return f"Calling {number}"

    return None
