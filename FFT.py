import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftfreq

fs = 1000
t = np.arange(0, 1, 1/fs)
signal = np.sin(2 * np.pi * 50 * t) + 0.5 * np.sin(2 * np.pi * 120 * t)
N = len(signal)
yf = fft(signal)
xf = fftfreq(N, 1/fs)[:N//2]

plt.figure(figsize=(12, 6))
plt.subplot(1, 2, 1)
plt.plot(t[:200], signal[:200])
plt.title('时域信号')
plt.xlabel('时间 (s)')

plt.subplot(1, 2, 2)
plt.plot(xf, 2.0/N * np.abs(yf[:N//2]))
plt.title('频谱')
plt.xlabel('频率 (Hz)')
plt.grid()
plt.tight_layout()
plt.show()


