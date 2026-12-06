
import subprocess


# ==========================================
# APP COMMANDS
# ==========================================

APPS = {
    "google chrome": ["cmd", "/c", "start", "", "chrome"],
    "chrome": ["cmd", "/c", "start", "", "chrome"],
    "visual studio code": ["code"],
    "vs code": ["code"],
    "calculator": ["calc"],
    "notepad": ["notepad"],
    "file explorer": ["explorer"]
}


def run(command):

    text = command.lower().strip()

    # ======================================
    # CLOSE APPS
    # ======================================

    if text.startswith(("close ", "band karo ", "band kar do ")):

        name = text

        for prefix in ("close ", "band karo ", "band kar do "):
            if name.startswith(prefix):
                name = name[len(prefix):].strip()
                break

        close_apps = {
            "notepad": "notepad.exe",
            "chrome": "chrome.exe",
            "calculator": "CalculatorApp.exe"
        }

        if name not in close_apps:
            return None

        return (
            f"Closing {name} requires confirmation. "
            "No application was closed Boss."
        )

    # ======================================
    # OPEN APPS
    # ======================================

    if not text.startswith(("open ", "khol ", "start ")):
        return None

    name = text

    for prefix in ("open ", "khol ", "start "):
        if name.startswith(prefix):
            name = name[len(prefix):].strip()
            break

    if name not in APPS:
        return None

    try:
        subprocess.Popen(APPS[name])
        return f"Opening {name} Boss."

    except (FileNotFoundError, OSError):
        return f"Sorry Boss, I couldn't find {name}."
