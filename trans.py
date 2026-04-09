from googletrans import Translator
from gtts import gTTS
from playsound import playsound
import os

# Create translator object
translator = Translator()

# Take input from user
text = input("Enter text in English: ")

# Translate to Kannada
translated = translator.translate(text, src='en', dest='kn')

print("Translated text in Kannada:")
print(translated.text)

# Convert translated text to speech
tts = gTTS(text=translated.text, lang='kn')

# Save audio file
file_name = "kannada_audio.mp3"
tts.save(file_name)

# Play the audio
playsound(file_name)

# Optional: delete file after playing
os.remove(file_name)