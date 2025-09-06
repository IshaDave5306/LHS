import numpy as np
import matplotlib.pyplot as plt

def sine_wave(A, f, phi, t):
    x = A * np.sin(2 * np.pi * f * t + phi)
    plt.plot(t, x)
    plt.title("Sine Wave")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return x

def cosine_wave(A, f, phi, t):
    x = A * np.cos(2 * np.pi * f * t + phi)
    plt.plot(t, x)
    plt.title("Cosine Wave")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return x

def exponential_signal(A, a, t):
    x = A * np.exp(a * t)
    plt.plot(t, x)
    plt.title("Exponential Signal")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return x

# -------------------------
# Call the functions
# -------------------------
t = np.linspace(0, 1, 500)  # time vector from 0 to 1 sec

sine_wave(1, 5, 0, t)        # amplitude=1, frequency=5 Hz, phase=0
cosine_wave(1, 5, np.pi/4, t)  # amplitude=1, frequency=5 Hz, phase=π/4
exponential_signal(1, 1, t)  # amplitude=1, growth rate=1
