
import os
from importlib import import_module
from pathlib import Path
import pygame

try:
    ElevenLabs = import_module("elevenlabs.client").ElevenLabs
except (ImportError, AttributeError):
    try:
        # Compatibility with older ElevenLabs SDK versions.
        ElevenLabs = import_module("elevenlabs").ElevenLabs
    except (ImportError, AttributeError) as exc:
        raise ImportError(
            "ElevenLabs SDK is unavailable. Install it with: pip install elevenlabs"
        ) from exc

# Load API key and Voice ID from .env without requiring python-dotenv.
env_file = Path(__file__).parent / ".env"
if env_file.is_file():
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip("\"'"))

API_KEY = os.getenv("ELEVENLABS_API_KEY")
VOICE_ID = os.getenv("ULTRON_VOICE_ID")

if not API_KEY or not VOICE_ID:
    raise ValueError(
        "ELEVENLABS_API_KEY ya ULTRON_VOICE_ID .env file mein missing hai."
    )

client = ElevenLabs(api_key=API_KEY)


def speak(text):
    if not text or not text.strip():
        return

    print("ULTRON is generating voice...")

    audio = client.text_to_speech.convert(
        voice_id=VOICE_ID,
        text=text,
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128"
    )

    output_file = Path(__file__).parent / "ultron_speech.mp3"

    with open(output_file, "wb") as file:
        for chunk in audio:
            file.write(chunk)

    print(f"Voice generated: {output_file}")

    pygame.mixer.init()
    pygame.mixer.music.load(str(output_file))
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
     pygame.time.Clock().tick(10)

    pygame.mixer.quit()


if __name__ == "__main__":
    speak(
        "नमस्ते! Main ULTRON hoon. "
        "Your personal AI assistant is ready. "
        "Aap mujhe apna command de sakte hain."
    )
