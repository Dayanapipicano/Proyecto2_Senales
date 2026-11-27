
"""
Representaciones analíticas de H(s) y H(z).
Las expresiones se evalúan numéricamente; la existencia de ROC se analiza aparte.
"""

# Funciones de transferencia de los sistemas continuos.
def transferencia_continua_sistema_a(s):
    return 5 / ((s + 2) ** 2 + 25) + (s + 2) / ((s + 2) ** 2 + 25)


def transferencia_continua_sistema_b(s):
    return 1 / (s + 3) + 1 / (s + 5)


# Funciones de transferencia de los sistemas discretos.
def transferencia_discreta_sistema_c(z):
    # Expresión algebraica formal. La secuencia del enunciado no tiene ROC común.
    return z / (z - 0.5) - (4 * z) / (1 - 4 * z)


def transferencia_discreta_sistema_d(z):
    return z**3 / (z**2 + z + 1)
