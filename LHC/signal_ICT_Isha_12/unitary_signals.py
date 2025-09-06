# unitary_signals.py
import numpy as np
import matplotlib.pyplot as plt

# Unit Step Signal
def unit_step(n):
    """Generate and plot a unit step signal"""
    x = np.where(n >= 0, 1, 0)  # 1 for n >= 0, else 0
    plt.stem(n, x)
    plt.title("Unit Step Signal")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return x

# Unit Impulse Signal
def unit_impulse(n):
    """Generate and plot a unit impulse signal"""
    x = np.where(n == 0, 1, 0)  # 1 at n=0, else 0
    plt.stem(n, x)
    plt.title("Unit Impulse Signal")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return x

# Ramp Signal
def ramp_signal(n):
    """Generate and plot a ramp signal"""
    x = np.maximum(0, n)  # 0 for n<0, else n
    plt.stem(n, x)
    plt.title("Ramp Signal")
    plt.xlabel("n")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.show()
    return x

# -------------------------
# Example usage
# -------------------------
if __name__ == "__main__":
    n = np.arange(-10, 10)  # n from -10 to 9
    unit_step(n)
    unit_impulse(n)
    ramp_signal(n)
