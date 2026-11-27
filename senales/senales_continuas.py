import numpy as np


# Señal continua A: exponencial decreciente.
def senal_a(t, amplitud=1.0, lam=1.0):
    """x(t) = A exp(-lambda*t) u(t)."""
    if amplitud <= 0 or lam <= 0:
        raise ValueError("A y lambda deben ser mayores que cero.")
    return amplitud * np.exp(-lam * t) * (t >= 0)


# Señal continua B: coseno multiplicado por el escalón unitario.
def senal_b(t, frecuencia=1.0):
    """x(t) = cos(2*pi*f0*t) u(t)."""
    if frecuencia <= 0:
        raise ValueError("La frecuencia debe ser mayor que cero.")
    return np.cos(2 * np.pi * frecuencia * t) * (t >= 0)
