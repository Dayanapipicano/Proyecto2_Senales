import numpy as np


# Señal discreta C: secuencia con valor cero en n=0.
def senal_c():
    """x[n] = [1, 1, 0, 1, 1], con n=0 en el tercer elemento."""
    n = np.arange(-2, 3)
    x = np.array([1, 1, 0, 1, 1], dtype=float)
    return n, x


# Señal discreta D: secuencia con valor uno en n=0.
def senal_d():
    """x[n] = [1, 0, 1, 0, 1], con n=0 en el tercer elemento."""
    n = np.arange(-2, 3)
    x = np.array([1, 0, 1, 0, 1], dtype=float)
    return n, x
