import librosa
import librosa.display
import matplotlib.pyplot as plt
y, sr = librosa.load(r'C:\Users\Priyadarshini S\Documents\sem8\sample_speech.wav')

print("Sampling Rate:", sr)
print("Duration:", len(y)/sr)

plt.figure(figsize=(10,4))
librosa.display.waveshow(y, sr=sr)
plt.title("Speech Signal Waveform")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.show()
