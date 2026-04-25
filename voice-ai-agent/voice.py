"""Voice input/output helpers."""

from __future__ import annotations

import speech_recognition as sr
import pyttsx3


_engine = pyttsx3.init()
_engine.setProperty("rate", 170)


def listen() -> str | None:
    """
    Capture microphone audio and convert speech to text.
    Returns None on recognition failure.
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        return text.strip()
    except sr.UnknownValueError:
        return None
    except sr.RequestError:
        return None


def speak(text: str) -> None:
    """Speak assistant response using offline TTS."""
    if not text:
        return
    _engine.say(text)
    _engine.runAndWait()
