import numpy as np
import matplotlib.pyplot as plt

# -------------------------
# Simple Signal Functions
# -------------------------

def time_shift(signal, k):
    # Shift signal by k units
    shifted = np.concatenate((np.zeros(k), signal)) if k > 0 else signal[abs(k):]
    plt.stem(shifted)                     # plot
    plt.title(f"Shifted Signal k={k}")
    plt.xlabel("n"); plt.ylabel("Amplitude"); plt.grid(True); plt.show()
    return shifted

def time_scale(signal, k):
    # Keep every k-th sample
    scaled = signal[::k]
    plt.stem(scaled)
    plt.title(f"Scaled Signal k={k}")
    plt.xlabel("n"); plt.ylabel("Amplitude"); plt.grid(True); plt.show()
    return scaled

def signal_addition(s1, s2):
    # Add two signals
    result = s1[:min(len(s1),len(s2))] + s2[:min(len(s1),len(s2))]
    plt.stem(result)
    plt.title("Signal Addition")
    plt.xlabel("n"); plt.ylabel("Amplitude"); plt.grid(True); plt.show()
    return result

def signal_multiplication(s1, s2):
    # Multiply two signals
    result = s1[:min(len(s1),len(s2))] * s2[:min(len(s1),len(s2))]
    plt.stem(result)
    plt.title("Signal Multiplication")
    plt.xlabel("n"); plt.ylabel("Amplitude"); plt.grid(True); plt.show()
    return result

# -------------------------
# Example
# -------------------------
if __name__ == "__main__":
    sig1 = np.arange(10)   # ramp 0..9
    sig2 = np.ones(10)*2   # constant 2

    time_shift(sig1, 3)       # shift right
    time_shift(sig1, -2)      # shift left
    time_scale(sig1, 2)       # keep every 2nd sample
    signal_addition(sig1, sig2)
    signal_multiplication(sig1, sig2)
