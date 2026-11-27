import numpy as np


# Calcula la convolución entre dos señales discretas.
def convolucion_discreta(n_x, x, n_h, h):
    """Convolución discreta bilateral finita: y[n] = sum_k x[k]h[n-k]."""
    n_x = np.asarray(n_x, dtype=int)
    n_h = np.asarray(n_h, dtype=int)
    x = np.asarray(x, dtype=float)
    h = np.asarray(h, dtype=float)

    # Verifica que las señales e índices tengan dimensiones válidas.
    if len(n_x) == 0 or len(n_h) == 0:
        raise ValueError("Las señales discretas no pueden estar vacías.")
    if len(n_x) != len(x) or len(n_h) != len(h):
        raise ValueError("Cada señal debe tener la misma cantidad de muestras que índices.")
    if np.any(np.diff(n_x) <= 0) or np.any(np.diff(n_h) <= 0):
        raise ValueError("Los índices discretos deben estar ordenados y no repetirse.")

    # Define el rango de índices de la señal resultante.
    n_y = np.arange(n_x[0] + n_h[0], n_x[-1] + n_h[-1] + 1)
    y = np.zeros(len(n_y), dtype=float)

    # Relaciona cada índice con su respectiva muestra.
    mapa_x = {int(n): x[i] for i, n in enumerate(n_x)}
    mapa_h = {int(n): h[i] for i, n in enumerate(n_h)}

    # Calcula la convolución mediante sumatorias.
    for i, ny in enumerate(n_y):
        acumulado = 0.0
        for nx, xv in mapa_x.items():
            acumulado += xv * mapa_h.get(int(ny - nx), 0.0)
        y[i] = acumulado

    return n_y, y


# Calcula la convolución continua mediante una suma de Riemann.
def convolucion_continua(t, x, h):
    """
    Convolución continua aproximada mediante una suma de Riemann:

        y(t) = integral x(tau) h(t-tau) d(tau)

    La integral se aproxima con sumas sobre una malla temporal uniforme.
    La operación se implementa con ciclos propios, sin np.convolve.
    x y h deben estar muestreadas sobre la misma malla t.
    """
    t = np.asarray(t, dtype=float)
    x = np.asarray(x, dtype=float)
    h = np.asarray(h, dtype=float)

    # Comprueba que los vectores tengan tamaños compatibles.
    if len(t) < 2:
        raise ValueError("Se necesitan al menos dos muestras temporales.")
    if len(x) != len(t) or len(h) != len(t):
        raise ValueError("Las señales x y h deben tener la misma longitud que t.")

    # Verifica que la malla temporal sea uniforme y creciente.
    diferencias = np.diff(t)
    dt = diferencias[0]
    if dt <= 0:
        raise ValueError("El vector de tiempo debe ser estrictamente creciente.")
    if not np.allclose(diferencias, dt):
        raise ValueError("La malla temporal debe ser uniforme.")

    # Prepara los vectores para almacenar la convolución completa.
    cantidad = len(t)
    cantidad_salida = 2 * cantidad - 1
    y_completa = np.zeros(cantidad_salida, dtype=float)

    # Suma de Riemann de la convolución para cada instante de salida.
    # El índice m representa el instante t_salida = 2*t[0] + m*dt.
    for m in range(cantidad_salida):
        acumulado = 0.0
        indice_inicio = max(0, m - (cantidad - 1))
        indice_fin = min(cantidad - 1, m)

        for k in range(indice_inicio, indice_fin + 1):
            acumulado += x[k] * h[m - k]

        y_completa[m] = acumulado * dt

    # Construye el vector de tiempo correspondiente a la salida.
    t_completa = 2 * t[0] + np.arange(cantidad_salida) * dt
    return t_completa, y_completa
