import numpy as np

# Polos y ceros de los sistemas continuos.

def polos_ceros_continuos_sistema_a():
    # H(s) = (s+7)/((s+2)^2+25)
    return np.array([-2 + 5j, -2 - 5j]), np.array([-7 + 0j])


def polos_ceros_continuos_sistema_b():
    # H(s) = (2s+8)/((s+3)(s+5))
    return np.array([-3 + 0j, -5 + 0j]), np.array([-4 + 0j])


# Polos y ceros de los sistemas discretos.

def polos_ceros_discretos_sistema_c():
    # H(z) formal = z(3-8z)/[(z-1/2)(1-4z)]
    return np.array([0.5 + 0j, 0.25 + 0j]), np.array([0j, 0.375 + 0j])


def polos_ceros_discretos_sistema_d():
    # Polos complejos y tres ceros ubicados en el origen.
    return np.array([(-1 + 1j*np.sqrt(3))/2, (-1 - 1j*np.sqrt(3))/2]), np.array([0j, 0j, 0j])
