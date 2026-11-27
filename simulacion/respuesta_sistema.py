import numpy as np
from simulacion.convolucion import convolucion_continua, convolucion_discreta


# Obtiene la salida de un sistema continuo mediante convolución.
def salida_continua(t, x, h):
    return convolucion_continua(t, x, h)


# Obtiene la salida de un sistema discreto mediante convolución.
def salida_discreta(n_x, x, n_h, h):
    return convolucion_discreta(n_x, x, n_h, h)
