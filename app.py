import numpy as np
import librosa
import noisereduce as nr
import soundfile as sf
import matplotlib.pyplot as plt
import sounddevice as sd

# ------------------ LOAD AUDIO ------------------
file_path = r"C:\Users\SAINATH\Downloads\Smartwavedenoiser.wav"
data, rate = librosa.load(file_path, sr=None)

# ------------------ NOISE SAMPLE ------------------
noise_part = data[0:int(0.5 * rate)]

# ------------------ NOISE REDUCTION ------------------
reduced_noise = nr.reduce_noise(
    y=data,
    y_noise=noise_part,
    sr=rate
)

# ------------------ CLEANING PERCENT CALCULATION ------------------
noise_removed = data - reduced_noise
original_power = np.sum(data**2)
noise_power = np.sum(noise_removed**2)

cleaning_percent = (1 - (noise_power / original_power)) * 100
print(f"Audio cleaned: {cleaning_percent:.2f}%")

# ------------------ MULTI-COLOR WAVEFORM FUNCTION ------------------
def plot_multicolor_waveform(signal, title, cmap="viridis"):
    """Plot waveform with colors based on amplitude level."""
    x = np.arange(len(signal))
    colors = np.abs(signal)  # amplitude magnitude for coloring
    scatter = plt.scatter(x, signal, c=colors, cmap=cmap, s=0.5)
    plt.title(title)
    plt.xlabel("Samples")
    plt.ylabel("Amplitude")
    plt.colorbar(scatter, label="Amplitude Level")  # add colorbar legend

# ------------------ ORIGINAL AUDIO PLOT ------------------
plt.figure(figsize=(10,4))
plot_multicolor_waveform(data, "Original Audio", cmap="coolwarm")
plt.tight_layout()
plt.show()

# ------------------ INTERACTIVE GRAPH ------------------
plt.figure(figsize=(12,5))

plt.subplot(2,1,1)
plot_multicolor_waveform(data, "Original Audio", cmap="coolwarm")

plt.subplot(2,1,2)
plot_multicolor_waveform(reduced_noise, "Cleaned Audio", cmap="plasma")

plt.suptitle(f"Noise Reduction: {cleaning_percent:.2f}%", fontsize=14)
plt.tight_layout()
plt.show()

# ------------------ SAVE FILE ------------------
output_file = "output_clean.wav"
sf.write(output_file, reduced_noise, rate)

# ------------------ PLAY AUDIO ------------------
print("Playing cleaned audio...")
reduced_noise = reduced_noise.astype(np.float32)
sd.play(reduced_noise, rate)
sd.wait()

print("Noise removal completed! File saved as output_clean.wav")