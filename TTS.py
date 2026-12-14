"""
TTS.py

Text-to-Speech (TTS) Demo
"""

import pyttsx3


# -----------------------------
# SETTINGS
# -----------------------------
TEXT = "Hello, this is a text-to-speech demo created using Python and pyttsx3."
OUTPUT_FILE = "output_audio.wav"


# -----------------------------
# INITIALIZE ENGINE
# -----------------------------
def initialize_engine():
    """
    Initialize the TTS engine.
    """

    # Initialize the pyttsx3 engine
    engine = pyttsx3.init()

    return engine


# -----------------------------
# CONFIGURE VOICE
# -----------------------------
def configure_voice(engine):
    """
    Configure voice properties.
    """

    # Get available voices
    voices = engine.getProperty('voices')

    # Set a voice
    engine.setProperty('voice', voices[0].id)

    # Set speaking rate (try values like 120–200)
    engine.setProperty('rate', 150)

    # (0.0 to 1.0)
    engine.setProperty('volume', 1.0)


# -----------------------------
# SPEAK TEXT
# -----------------------------
def speak_text(engine, text):
    """
    Play the speech audio.
    """

    # Use engine to speak the text
    engine.say(text)

    # Run the speech engine
    engine.runAndWait()


# -----------------------------
# SAVE AUDIO TO FILE
# -----------------------------
def save_to_file(engine, text, filename):
    """
    Save speech to an audio file.
    """

    # Save text to file
    engine.save_to_file(text, filename)

    # Run the engine to complete saving
    engine.runAndWait()


# -----------------------------
# MAIN
# -----------------------------
def main():
    print("Initializing TTS engine...")

    try:
        # Call initialize_engine()
        engine = initialize_engine()
    except Exception as e:
        print("ERROR initializing engine:", e)
        return

    # Configure voice settings
    configure_voice(engine)

    print("\nText to synthesize:")
    print(TEXT)

    print("\nPlaying speech...")
    # Call speak_text()
    speak_text(engine, TEXT)

    print(f"\nSaving audio to {OUTPUT_FILE}...")
    # Call save_to_file()
    save_to_file(engine, TEXT, OUTPUT_FILE)

    print("\nDone! Your audio file should be saved.")


if __name__ == "__main__":
    main()