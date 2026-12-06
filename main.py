from brain import Brain
from config import OPENROUTER_API_KEY
from modules.listener import listen
from ultron_voice import speak

# ==========================================
# Ultron STATUS
# ==========================================

try:
    from importlib import import_module

    status_client = import_module("Ultron_status_client")
    set_status = status_client.set_status
    set_command = status_client.set_command
except ImportError:

    def set_status(status):
        print(f"[STATUS] {status}")

    def set_command(command):
        print(f"[COMMAND] {command}")


# ==========================================
# API CHECK
# ==========================================

if OPENROUTER_API_KEY:
    print("✅ OpenRouter API Key Loaded Successfully")
else:
    print("❌ OpenRouter API Key Not Found!")


# ==========================================
# BRAIN
# ==========================================

brain = Brain()


# ==========================================
# START
# ==========================================

print("=" * 50)
print("🤖 Ultron AI")
print("=" * 50)
print("🎤 Voice mode activated")
print("Say 'Bye Ultron' to close Ultron.")
print("=" * 50)

set_status("IDLE")


# ==========================================
# MAIN LOOP
# ==========================================

while True:

    try:

        # ----------------------------------
        # LISTEN
        # ----------------------------------

        user = listen()

        if not user:
            set_status("IDLE")
            continue

        command = user.lower().strip()

        set_command(user)

        # ----------------------------------
        # EXIT
        # ----------------------------------

        exit_words = [
            "exit",
            "bye",
            "bye Ultron",
            "goodbye",
            "goodbye Ultron",
            "good bye",
            "good bye Ultron",
            "close Ultron",
            "stop Ultron",
            "stop Ultron ai",
            "quit"
        ]

        if command in exit_words:

            print("\nUltronAI : Goodbye Sir.")

            set_status("SPEAKING")

            speak("Goodbye Sir.")

            set_status("IDLE")

            break

        # ----------------------------------
        # THINK
        # ----------------------------------

        set_status("THINKING")

        print("\n🧠 Ultron is thinking...")

        answer = brain.think(user)

        print(
            f"\n🤖 UltronAI : {answer}"
        )

        # ----------------------------------
        # SPEAK
        # ----------------------------------

        set_status("SPEAKING")

        speak(answer)

        # ----------------------------------
        # READY
        # ----------------------------------

        set_status("IDLE")

    except KeyboardInterrupt:

        print("\n\n🛑 Ultron stopped.")

        set_status("IDLE")

        break

    except Exception as e:

        print(
            f"\n❌ Ultron Error: {e}"
        )

        set_status("ERROR")

        try:
            speak(
                "Sorry Sir, something went wrong."
            )
        except Exception:
            pass

        set_status("IDLE")