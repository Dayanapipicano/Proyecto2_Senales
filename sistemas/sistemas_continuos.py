
import numpy as np


# Respuesta al impulso del sistema continuo A.
def sistema_a(t):
    """h(t) = exp(-2t)[sin(5t)+cos(5t)]u(t)."""
    return np.exp(-2 * t) * (np.sin(5 * t) + np.cos(5 * t)) * (t >= 0)


# Respuesta al impulso del sistema continuo B.
def sistema_b(t):
    """h(t) = [exp(-3t)+exp(-5t)]u(t)."""
    return (np.exp(-3 * t) + np.exp(-5 * t)) * (t >= 0)
