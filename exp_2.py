import numpy as np
import matplotlib.pyplot as plt

# --------- THEORY ---------
# DSB-SC (Double Sideband Suppressed Carrier) modulation:
# s(t) = Ac * Am * cos(wc * t) * cos(wm * t)
# Ac = Carrier Amplitude
# Am = Message Amplitude
# wc = Carrier Frequency (rad/s)
# wm = Message Frequency (rad/s)

def dsb_sc_modulation(Ac, Am, wc, wm, N, Ts):
    t = np.arange(N) * Ts  # Time vector
    s_t = Ac * Am * np.cos(wc * t) * np.cos(wm * t)  # DSB-SC signal

    # ---- Time Domain Plot ----
    plt.figure(figsize=(12, 8))
    plt.subplot(3, 1, 1)
    plt.plot(t, s_t, color='blue')
    plt.title("DSB-SC Modulated Wave (Time Domain)")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.xlim(0, 20)

    # ---- Frequency Domain Plot (Double-Sided FFT) ----
    Fs = 1 / Ts  # Sampling frequency
    freq = np.fft.fftfreq(N, Ts) * 2 * np.pi  # Frequency in rad/s
    S_f = np.fft.fft(s_t) / N  # Normalized FFT

    plt.subplot(3, 1, 2)
    plt.stem(freq, np.abs(S_f), basefmt=" ", linefmt='r', markerfmt='x')
    plt.title("Magnitude Spectrum (Double-Sided)")
    plt.xlabel("Frequency (rad/s)")
    plt.ylabel("Magnitude")
    plt.grid(True)
    plt.xlim(-10, 10)

    # ---- Single-Sided Spectrum ----
    freq_pos = freq[freq >= 0]
    mag_pos = np.abs(S_f[freq >= 0])
    mag_pos[1:] *= 2  # Double magnitude except DC

    plt.subplot(3, 1, 3)
    plt.stem(freq_pos, mag_pos, basefmt=" ", linefmt='g', markerfmt='o')
    plt.title("Single-Sided Spectrum (Zoomed)")
    plt.xlabel("Frequency (rad/s)")
    plt.ylabel("Magnitude")
    plt.grid(True)
    plt.xlim(1.6, 3.0)

    plt.tight_layout()
    plt.show()
    Ac = 1
    Am = 1
    wc = 0.8 * np.pi
    wm = 0.1 * np.pi
    N =2000
    Ts = 0.1

    print("Running DBS-sc mDULATION")
    dsb_sc_modulation(Ac, Am, wc, wm, N, Ts)
    print("SIMULATION COMPLETE")
    

