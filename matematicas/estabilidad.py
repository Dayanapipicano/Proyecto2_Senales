def estabilidad_sistema(nombre):
    # Estabilidad de cada sistema según su ROC.
    resultados = {
        "Sistema A": (True, "Estable: la ROC Re(s)>-2 contiene el eje jω."),
        "Sistema B": (True, "Estable: la ROC Re(s)>-3 contiene el eje jω."),
        "Sistema C": (False, "Inestable: no existe ROC bilateral común para la respuesta impulsional indicada."),
        "Sistema D": (False, "Inestable: la ROC |z|<1 no contiene el círculo unitario."),
    }

    # Verifica que el sistema exista.
    if nombre not in resultados:
        raise ValueError("Sistema no reconocido.")

    return resultados[nombre]


def causalidad_sistema(nombre):
    # Clasificación de causalidad de cada sistema.
    resultados = {
        "Sistema A": "Causal: h(t)=0 para t<0.",
        "Sistema B": "Causal: h(t)=0 para t<0.",
        "Sistema C": "Bilateral: tiene componentes para n>=0 y para n<=-1.",
        "Sistema D": "Anticausal, tal como especifica el enunciado.",
    }

    # Verifica que el sistema exista.
    if nombre not in resultados:
        raise ValueError("Sistema no reconocido.")

    return resultados[nombre]
