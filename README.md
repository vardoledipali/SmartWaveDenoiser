SmartWave Denoiser 🎧

SmartWave Denoiser is a Python-based audio noise reduction project that removes background noise from audio recordings using machine learning-based noise reduction techniques. It also visualizes the original and cleaned audio waveforms with colorful amplitude plots, calculates the estimated cleaning percentage, saves the processed audio, and plays it back.

This project was developed and tested using PyCharm.

📌 Features
🎵 Load audio files (.wav)
🔇 Reduce background noise using the noisereduce library
📊 Calculate estimated audio cleaning percentage
🌈 Display colorful waveform visualizations
💾 Save cleaned audio as a new WAV file
▶️ Play cleaned audio directly
📈 Compare original and cleaned waveforms
🛠️ Technologies Used
Python 3.x
PyCharm IDE
NumPy
Librosa
Noisereduce
SoundFile
Matplotlib
SoundDevice
📂 Project Structure
SmartWave-Denoiser/
│
├── SmartWaveDenoiser.py
├── Smartwavedenoiser.wav
├── output_clean.wav
├── README.md
├── requirements.txt
└── screenshots/
      ├── original_waveform.png
      ├── cleaned_waveform.png
      └── comparison.png
📦 Installation

Clone the repository:

git clone https://github.com/vardoledipali/SmartWave-Denoiser.git

Move into the project directory:

cd SmartWave-Denoiser

Install the required libraries:

pip install -r requirements.txt

Or install manually:

pip install numpy librosa noisereduce soundfile matplotlib sounddevice
▶️ How to Run
Open the project in PyCharm.
Place your .wav file in the project folder.
Update the file path:
file_path = r"your_audio_file.wav"
Run:
python SmartWaveDenoiser.py
⚙️ Working Process
Load the audio file.
Extract the first 0.5 seconds as the noise sample.
Apply noise reduction.
Calculate the estimated cleaning percentage.
Plot the original waveform.
Plot the cleaned waveform.
Save the cleaned audio.
Play the processed audio.
