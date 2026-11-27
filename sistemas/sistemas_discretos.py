import numpy as np


# Respuesta al impulso del sistema discreto C.
def sistema_c(n):
    """
    h[n] = (1/2)^n u[n] - (1/4)^n u[-n-1].
    Se evalúa directamente sobre los índices enteros recibidos.
    """
    n = np.asarray(n, dtype=int)
    parte_derecha = (0.5 ** n) * (n >= 0)
    parte_izquierda = (0.25 ** n) * (n <= -1)
    return parte_derecha - parte_izquierda


# Respuesta al impulso del sistema discreto D, de tipo anticausal.
def sistema_d_anticausal(n):
    """
    Respuesta impulsional del sistema:
    y[n-1]+y[n-2]+y[n-3]=x[n], anticausal.

    H(z)=z^3/(1+z+z^2). Su expansión anticausal tiene:
    h[-3]=1, h[-4]=-1, h[-5]=0 y patrón periódico hacia n negativos.
    Se devuelve una ventana finita para simulación/visualización.
    """
    n = np.asarray(n, dtype=int)
    h = np.zeros(n.shape, dtype=float)

    # Asigna los valores de la respuesta impulsional para n <= -3.
    for i, ni in np.ndenumerate(n):
        if ni <= -3:
            k = -3 - int(ni)
            patron = (1.0, -1.0, 0.0)
            h[i] = patron[k % 3]

    return h
