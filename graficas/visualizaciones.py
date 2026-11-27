"""
Funciones para visualizar las señales, polos, ceros,
regiones de convergencia y respuestas en frecuencia.
"""

import numpy as np
import matplotlib.pyplot as plt


# Gráfica de señales continuas.
def graficar_senal_continua(ax, t, x, titulo):
    ax.plot(t, x)
    ax.set_title(titulo)
    ax.set_xlabel("Tiempo (s)")
    ax.set_ylabel("Amplitud")
    ax.grid(True)


# Gráfica de señales discretas.
def graficar_senal_discreta(ax, n, x, titulo):
    ax.stem(n, x)
    ax.set_title(titulo)
    ax.set_xlabel("n")
    ax.set_ylabel("Amplitud")
    ax.grid(True)


from matplotlib.patches import Circle, Patch
import numpy as np


# Representación de polos, ceros y región de convergencia.
def graficar_polos_ceros(ax, polos, ceros, nombre_sistema, tipo):
    """
    Grafica polos, ceros y región de convergencia
    en un único plano complejo.
    """

    # Dibujar polos
    if len(polos):
        ax.scatter(
            np.real(polos), np.imag(polos),
            marker="x", color="red", s=90,
            linewidths=2, label="Polos", zorder=4
        )

    # Dibujar ceros
    if len(ceros):
        ax.scatter(
            np.real(ceros), np.imag(ceros),
            marker="o", facecolors="none",
            edgecolors="blue", s=90,
            linewidths=2, label="Ceros", zorder=4
        )

    if tipo == "Continuo":

        # Configuración del plano S y su región de convergencia.
        if nombre_sistema == "Sistema A":
            limite_roc = -2
            ax.set_xlim(-10, 4)
            ax.set_ylim(-8, 8)

        elif nombre_sistema == "Sistema B":
            limite_roc = -3
            ax.set_xlim(-7, 2)
            ax.set_ylim(-3, 3)

        # Sombrear la región Re(s) > límite
        ax.axvspan(
            limite_roc, ax.get_xlim()[1],
            color="green", alpha=0.16,
            label="Región de convergencia",
            zorder=0
        )

        # Frontera de la ROC
        ax.axvline(
            limite_roc, color="green",
            linestyle="--", linewidth=1.5,
            label="Frontera ROC"
        )

        ax.set_xlabel("Parte real de s")
        ax.set_ylabel("Parte imaginaria de s")

    else:

        # Configuración del plano Z y círculo unitario.
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.5)

        # Círculo unitario como referencia
        circulo = Circle(
            (0, 0), 1,
            fill=False,
            color="black",
            linestyle="--",
            linewidth=1.5,
            label="Círculo unitario",
            zorder=2
        )
        ax.add_patch(circulo)

        if nombre_sistema == "Sistema D":

            # ROC: |z| < 1
            region = Circle(
                (0, 0), 1,
                facecolor="green",
                alpha=0.16,
                edgecolor="green",
                linewidth=1.5,
                label="Región de convergencia",
                zorder=0
            )
            ax.add_patch(region)

        elif nombre_sistema == "Sistema C":

            # Indica que no existe una ROC común.
            ax.text(
                0.5, 0.08,
                "No existe ROC común",
                transform=ax.transAxes,
                ha="center",
                color="darkred",
                fontsize=9,
                fontweight="bold"
            )

        ax.set_xlabel("Parte real de z")
        ax.set_ylabel("Parte imaginaria de z")

    # Líneas de referencia y presentación del plano complejo.
    ax.axhline(0, color="gray", linewidth=0.7, zorder=1)
    ax.axvline(0, color="gray", linewidth=0.7, zorder=1)

    ax.set_title(
       f"Plano {'s' if tipo == 'Continuo' else 'z'}: "
       "polos, ceros y ROC",
       pad=-5
    )

    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, alpha=0.35)

    # Indicadores al lado derecho del diagrama.
    ax.legend(
       loc="center left",
       bbox_to_anchor=(1.02, 0.5),
       fontsize=8,
       frameon=True
    )


# Gráfica de magnitud de la respuesta en frecuencia.
def graficar_respuesta_frecuencia(ax, frecuencia, respuesta, titulo):
    ax.plot(frecuencia, np.abs(respuesta), label="Magnitud")
    ax.set_title(titulo)
    ax.set_xlabel("Frecuencia angular")
    ax.set_ylabel("|H|")
    ax.grid(True)
