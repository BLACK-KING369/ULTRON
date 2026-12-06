import os
import sys
import subprocess

ROOT_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

PYTHON = sys.executable


def main():
    # Start Ultron HUD
    hud = subprocess.Popen(
        [
            PYTHON,
            os.path.join(
                ROOT_DIR,
                "ui",
                "Ultron_hud.py"
            )
        ],
        cwd=ROOT_DIR
    )

    # Start Ultron AI
    Ultron = subprocess.Popen(
        [
            PYTHON,
            os.path.join(
                ROOT_DIR,
                "main.py"
            )
        ],
        cwd=ROOT_DIR
    )

    try:
        hud.wait()
        Ultron.wait()

    except KeyboardInterrupt:
        print("\n🛑 Closing Ultron AI...")

    finally:
        for process in (hud, Ultron):
            if process.poll() is None:
                process.terminate()

        print("✅ Ultron AI closed.")


if __name__ == "__main__":
    main()