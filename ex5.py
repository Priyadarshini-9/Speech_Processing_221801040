import speech_recognition as sr

r = sr.Recognizer()

with sr.AudioFile(r'C:\Users\Priyadarshini S\Documents\sem8\harvard.wav') as source:
    audio = r.record(source)

try:
    text = r.recognize_google(audio)
    print("Recognized Text:", text)
except:
    print("Speech not recognized")
