import speech_recognition as sr
import pyttsx3
from googletrans import Translator


def speak_audio(message, lang="en"):
    speaker = pyttsx3.init()
    speaker.setProperty('rate', 150)
    voice_list = speaker.getProperty('voices')

    if lang == "en":
        speaker.setProperty('voice', voice_list[0].id)
    else:
        speaker.setProperty('voice', voice_list[1].id)

    speaker.say(message)
    speaker.runAndWait()


def capture_speech():
    listener = sr.Recognizer()

    with sr.Microphone() as mic:
        print("Speak in English now...")
        recorded_audio = listener.listen(mic)

    try:
        print("Recognizing...")
        spoken_text = listener.recognize_google(recorded_audio, language="en-US")
        print(f"You said: {spoken_text}")
        return spoken_text

    except sr.UnknownValueError:
        print("Couldnt understand audio")

    except sr.RequestError as err:
        print(f"API error {err}")
        return ""


def convert_text(text, target_lang="es"):
    translator_service = Translator()
    translated = translator_service.translate(text, dest=target_lang)
    print(f"Translated text: {translated.text}")
    return translated.text


def show_language_menu():
    print("Available Languages:")
    print("1. Hindi (hi)")
    print("2. Tamil (ta)")
    print("3. Telugu (te)")
    print("4. Bengali (bn)")
    print("5. Marathi (mr)")
    print("6. Gujarati (gu)")
    print("7. Malayalam (ml)")
    print("8. Punjabi (pa)")
    print("9. Spanish (es)")
    print("10. French (fr)")
    print("11. German (de)")
    print("12. Japanese (ja)")
    print("13. Chinese (zh-cn)")
    print("14. Arabic (ar)")
    print("15. Russian (ru)")

    selection = input("Enter the number of the language you wnat:  ")

    lang_codes = {
        "1": "hi", "2": "ta", "3": "te", "4": "bn", "5": "mr",
        "6": "gu", "7": "ml", "8": "pa", "9": "es", "10": "fr",
        "11": "de", "12": "ja", "13": "zh-cn", "14": "ar", "15": "ru"
    }

    return lang_codes.get(selection, "es")


def main():
    chosen_lang = show_language_menu()
    user_text = capture_speech()

    if user_text:
        result_text = convert_text(user_text, chosen_lang)
