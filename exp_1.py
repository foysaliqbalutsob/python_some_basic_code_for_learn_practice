import numpy as np
import matplotlib.pyplot as plt

# === FULL AMPLITUDE MODULATION (AM) ===
# Modulated signal: s(t) = Ac * [1 + μ * cos(wm * t)] * cos(wc * t)

def plot_am_signal(wc, wm, N, ts, mu, title):
    t = np.arange(N) * ts  # Time axis
    Ac = 1  # Carrier amplitude

    # Generate AM signal
    st = Ac * (1 + mu * np.cos(wm * t)) * np.cos(wc * t)

    # Plot time-domain signal
    plt.figure(figsize=(12, 8))
    plt.subplot(3, 1, 1)
    plt.plot(t, st)
    plt.title(f"{title} - Time Domain (mu={mu})")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)

    # FFT for frequency domain
    fs = 1 / ts
    freq = np.fft.fftfreq(N, ts) * 2 * np.pi  # rad/s
    fft_vals = np.fft.fft(st)
    mag = np.abs(fft_vals) / N

    # Plot full frequency spectrum
    plt.subplot(3, 1, 2)
    plt.stem(freq, mag, basefmt=" ", linefmt="red", markerfmt="x")
    plt.title("Frequency Spectrum (Double-sided)")
    plt.xlabel("Frequency (rad/s)")
    plt.ylabel("Magnitude")
    plt.grid(True)
    plt.xlim([-1.5 * wc, 1.5 * wc])

    # Plot zoomed-in positive frequency
    freq_pos = freq[freq >= 0]
    mag_pos = mag[freq >= 0]
    mag_pos[1:] *= 2  # Single-sided adjustment

    plt.subplot(3, 1, 3)
    plt.stem(freq_pos, mag_pos, basefmt=" ", linefmt="green", markerfmt="o")
    plt.title("Zoomed Spectrum (Positive Frequencies)")
    plt.xlabel("Frequency (rad/s)")
    plt.ylabel("Magnitude")
    plt.grid(True)
    plt.xlim([wc - 0.2, wc + 0.2])

    plt.tight_layout()
    plt.show()
    # === MAIN CODE ===
wc = 0.8 * np.pi     # Carrier frequency (rad/s)
wm = 0.1 * np.pi     # Message frequency (rad/s)
N = 2000             # Number of samples
ts = 0.1             # Sampling time (s)

print("Generating AM waveforms...\n")

# Plot for mu = 0.5 (under-modulation)
plot_am_signal(wc, wm, N, ts, 0.5, "AM with 50% Modulation")

# Plot for mu = 1.0 (perfect modulation)
plot_am_signal(wc, wm, N, ts, 1.0, "AM with 100% Modulation")

# Plot for mu = 2.0 (over-modulation)
plot_am_signal(wc, wm, N, ts, 2.0, "AM with 200% Modulation")

print("Done! All plots generated.")