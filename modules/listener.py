
import speech_recognition as sr
import sounddevice as sd
import numpy as np
import tempfile
import os

try:
    from Ultron_status_client import set_status, set_command
except ImportError:
    def set_status(status):
        print(f"[STATUS] {status}")

    def set_command(command):
        print(f"[COMMAND] {command}")


SAMPLE_RATE = 16000
CHANNELS = 1

SILENCE_LIMIT = 3.0
BLOCK_DURATION = 0.25
MAX_RECORD_SECONDS = 120

recognizer = sr.Recognizer()


def find_microphone():
    try:
        devices = sd.query_devices()

        for index, device in enumerate(devices):
            if device["max_input_channels"] > 0:
                return index

        return None

    except Exception as e:
        print(f"Microphone error: {e}")
        return None


def listen():
    if sd is None or np is None:
        print("sounddevice or numpy is not installed.")
        return None

    mic = find_microphone()

    if mic is None:
        print("Microphone not found.")
        return None

    print(f"🎤 Selected microphone: {sd.query_devices(mic)['name']}")

    audio_frames = []
    started = False
    silence_time = 0.0
    elapsed = 0.0

    # Voice threshold; adjusts to room noise after initial capture.
    threshold = 0.015

    set_status("LISTENING")
    print("🎤 Listening... Speak now Sir.")

    try:
        with sd.InputStream(
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="float32",
            device=mic,
            blocksize=int(SAMPLE_RATE * BLOCK_DURATION)
        ) as stream:

            while elapsed < MAX_RECORD_SECONDS:
                data, overflowed = stream.read(
                    int(SAMPLE_RATE * BLOCK_DURATION)
                )

                if overflowed:
                    print("Microphone buffer overflow.")

                audio = data.flatten()
                volume = float(np.sqrt(np.mean(audio ** 2)))

                elapsed += BLOCK_DURATION

                if not started:
                    if volume > threshold:
                        started = True
                        audio_frames.append(audio.copy())
                        print("🔴 Voice detected...")
                    continue

                audio_frames.append(audio.copy())

                if volume < threshold:
                    silence_time += BLOCK_DURATION
                else:
                    silence_time = 0.0

                if silence_time >= SILENCE_LIMIT:
                    break

        if not started or not audio_frames:
            set_status("IDLE")
            return None

        recording = np.concatenate(audio_frames)
        recording = np.clip(recording, -1.0, 1.0)

        audio_bytes = (recording * 32767).astype(np.int16).tobytes()

        audio_data = sr.AudioData(
            audio_bytes,
            SAMPLE_RATE,
            2
        )

        set_status("PROCESSING")
        print("🧠 Processing your speech...")

        try:
            text = recognizer.recognize_google(
                audio_data,
                language="en-IN"
            )

            if text:
                set_command(text)
                set_status("IDLE")
                return text

        except sr.UnknownValueError:
            print("Speech not understood.")

        except sr.RequestError as e:
            print(f"Speech recognition service error: {e}")
            set_status("ERROR")

        set_status("IDLE")
        return None

    except Exception as e:
        print(f"Listening error: {e}")
        set_status("ERROR")
        return None
