import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, lfilter

# --- Parameters ---
wc, wm = 0.8*np.pi, 0.1*np.pi
t = np.arange(0, 200.1, 0.1)
lt, Fs = len(t), 1/0.1

# --- Signals ---
carrier = np.cos(wc * t)
modulated = np.cos(wc * t) * np.cos(wm * t)
detected = carrier * modulated

# --- FFT Helper Function ---
def compute_fft(signal, Fs):
    N = len(signal)
    freq = np.fft.fftfreq(N, d=1/Fs) * 2*np.pi
    fft_mag = np.abs(np.fft.fft(signal) / N)
    return freq[:N//2], fft_mag[:N//2]

# --- Filtering ---
b, a = butter(3, 0.025)  # Low-pass filter
filtered = lfilter(b, a, detected)

# --- Plotting ---
plt.figure(figsize=(12, 10))

plt.subplot(4,1,1)
plt.plot(t, detected)
plt.title("1. Coherent Detector Output (Time Domain)")
plt.xlabel("Time (s)"); plt.ylabel("Amplitude"); plt.grid(True)

plt.subplot(4,1,2)
f1, mag1 = compute_fft(detected, Fs)
plt.plot(f1, mag1)
plt.title("2. FFT of Coherent Detector Output"); plt.xlabel("Freq (rad/s)"); plt.grid(True); plt.xlim(0, 3*np.pi)

plt.subplot(4,1,3)
plt.plot(t, filtered)
plt.title("3. Filtered Output (Time Domain)")
plt.xlabel("Time (s)"); plt.ylabel("Amplitude"); plt.grid(True)

plt.subplot(4,1,4)
f2, mag2 = compute_fft(filtered, Fs)
plt.plot(f2, mag2)
plt.title("4. FFT of Filtered Output")
plt.xlabel("Freq (rad/s)"); plt.grid(True); plt.xlim(0, 5)

plt.tight_layout()
plt.show()
print("Coherent detection simulation complete.")