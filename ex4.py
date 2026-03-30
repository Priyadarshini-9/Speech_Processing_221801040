import librosa
import librosa.display
import matplotlib.pyplot as plt

y, sr = librosa.load(r'C:\Users\Priyadarshini S\Documents\sem8\sample_speech.wav')

mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)

plt.figure(figsize=(10,4))
librosa.display.specshow(mfcc, x_axis='time')
plt.colorbar()
plt.title("MFCC Features")
plt.show()
