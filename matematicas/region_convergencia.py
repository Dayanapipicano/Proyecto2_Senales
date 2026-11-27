def roc_sistema(nombre):
    # Región de convergencia correspondiente a cada sistema.
    rocs = {
        "Sistema A": "Re(s) > -2",
        "Sistema B": "Re(s) > -3",
        "Sistema C": "No existe ROC común: se requiere |z| > 1/2 y |z| < 1/4 simultáneamente.",
        "Sistema D": "|z| < 1 (anticausal; la circunferencia unidad no pertenece a la ROC)",
    }

    # Verifica que el sistema exista.
    if nombre not in rocs:
        raise ValueError("Sistema no reconocido.")

    return rocs[nombre]
