import os
import pyttsx3
from django.conf import settings


def generate_audio_for_page(text, page_number):
    """
    Converts text into an audio file for a specific page.
    """

    audio_dir = os.path.join(settings.MEDIA_ROOT, 'audio')
    os.makedirs(audio_dir, exist_ok=True)

    audio_path = os.path.join(audio_dir, f'page_{page_number}.wav')

    # Do not regenerate if already exists
    if os.path.exists(audio_path):
        return audio_path

    engine = pyttsx3.init('sapi5')
    engine.setProperty('rate', 160)

    engine.save_to_file(text, audio_path)
    engine.runAndWait()
    engine.stop()

    return audio_path
