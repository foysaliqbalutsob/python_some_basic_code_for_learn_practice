import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, lfilter

# AM Modulation
def am_mod(mu, m, ts, fc):
    t = np.arange(len(m)) * ts
    c = np.cos(2 * np.pi * fc * t)
    m_n = m / np.max(np.abs(m)) if np.max(np.abs(m)) != 0 else m
    return (1 + mu * m_n) * c

# AM Demodulation (Envelope Detection)
def am_demod(u, ts, fc):
    Fs = 1 / ts
    cutoff = (fc / 50) / (Fs / 2)
    b, a = butter(2, min(cutoff, 0.99))
    env = lfilter(b, a, np.abs(u))
    t = np.arange(len(u)) * ts
    return t, env

# Parameters
Am, mu, fc, fm, ts = 1.0, 0.5, 20000, 1000, 1e-5
duration = 5 / fm
t = np.arange(0, duration, ts)
m = Am * np.sin(2 * np.pi * fm * t)
u = am_mod(mu, m, ts, fc)
t_env, m_rec = am_demod(u, ts, fc)

# Plotting
plt.figure(figsize=(10, 8))
plt.subplot(3, 1, 1)
plt.plot(t, m); plt.title('Message Signal'); plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, u); plt.title('AM Signal'); plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t_env, m_rec); plt.title('Demodulated Signal'); plt.grid(True)

plt.tight_layout()
plt.show()