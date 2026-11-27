import numpy as np
from matematicas.transformadas import (
    transferencia_continua_sistema_a, transferencia_continua_sistema_b,
    transferencia_discreta_sistema_c, transferencia_discreta_sistema_d
)

# Calcula la respuesta en frecuencia de los sistemas continuos.
def respuesta_frecuencia_continua(nombre, omega):
    # Evalúa la función de transferencia sobre el eje imaginario.
    s = 1j * np.asarray(omega, dtype=float)

    if nombre == "Sistema A":
        return transferencia_continua_sistema_a(s)
    if nombre == "Sistema B":
        return transferencia_continua_sistema_b(s)

    raise ValueError("Sistema continuo no reconocido.")


# Calcula la respuesta en frecuencia de los sistemas discretos.
def respuesta_frecuencia_discreta(nombre, omega):
    # La respuesta en frecuencia requiere que el círculo unidad esté en la ROC.
    if nombre == "Sistema C":
        raise ValueError("No existe respuesta en frecuencia: el sistema C no tiene ROC común.")
    if nombre == "Sistema D":
        raise ValueError("No existe respuesta en frecuencia: el círculo unidad no pertenece a la ROC.")

    raise ValueError("Sistema discreto no reconocido.")
