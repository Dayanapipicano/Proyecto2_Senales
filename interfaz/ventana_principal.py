import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from senales.senales_continuas import senal_a, senal_b
from senales.senales_discretas import senal_c, senal_d
from sistemas.sistemas_continuos import sistema_a, sistema_b
from sistemas.sistemas_discretos import sistema_c, sistema_d_anticausal
from simulacion.respuesta_sistema import salida_continua, salida_discreta
from matematicas.polos_ceros import (
    polos_ceros_continuos_sistema_a, polos_ceros_continuos_sistema_b,
    polos_ceros_discretos_sistema_c, polos_ceros_discretos_sistema_d
)
from matematicas.region_convergencia import roc_sistema
from matematicas.estabilidad import estabilidad_sistema, causalidad_sistema
from matematicas.respuesta_frecuencia import respuesta_frecuencia_continua
from graficas.visualizaciones import (
    graficar_senal_continua, graficar_senal_discreta,
    graficar_polos_ceros, graficar_respuesta_frecuencia
)
"""
Interfaz gráfica del simulador de señales y sistemas.
Permite seleccionar señales y sistemas, configurar parámetros,
ejecutar simulaciones y visualizar los resultados.
"""

class Aplicacion:
    """Interfaz para seleccionar, simular y analizar sistemas LTI."""

    def __init__(self, raiz):
        self.raiz = raiz
        self.raiz.title("Laboratorio de señales y sistemas | Simulador LTI")
        self.raiz.geometry("1280x850")
        self.raiz.minsize(1050, 720)
        self.raiz.configure(bg="#eef2f7")
        self._configurar_estilos()
        self._crear_encabezado()
        self._crear_controles()
        self._crear_panel_resultados()

        self.tipo.trace_add("write", self.actualizar_opciones)
        self.senal.trace_add("write", self.actualizar_parametros)
        self.actualizar_opciones()
        self.simular()

    def _configurar_estilos(self):
        estilo = ttk.Style()
        try:
            estilo.theme_use("clam")
        except tk.TclError:
            pass
        estilo.configure("App.TFrame", background="#eef2f7")
        estilo.configure("Card.TFrame", background="#ffffff")
        estilo.configure("Title.TLabel", background="#172554", foreground="#ffffff",
                          font=("Segoe UI", 20, "bold"))
        estilo.configure("Subtitle.TLabel", background="#172554", foreground="#dbeafe",
                          font=("Segoe UI", 10))
        estilo.configure("Section.TLabel", background="#ffffff", foreground="#172554",
                          font=("Segoe UI", 11, "bold"))
        estilo.configure("Normal.TLabel", background="#ffffff", foreground="#334155",
                          font=("Segoe UI", 9))
        estilo.configure("Info.TLabel", background="#e0f2fe", foreground="#0c4a6e",
                          font=("Segoe UI", 9), padding=10)
        estilo.configure("Accent.TButton", font=("Segoe UI", 10, "bold"),
                          foreground="#ffffff", background="#2563eb", padding=(18, 9))
        estilo.map("Accent.TButton", background=[("active", "#1d4ed8")])

    def _crear_encabezado(self):
        header = tk.Frame(self.raiz, bg="#172554", padx=24, pady=18)
        header.pack(fill=tk.X)
        ttk.Label(header, text="SIMULACIÓN DE SISTEMAS LTI",
                  style="Title.TLabel").pack(anchor="w")
        ttk.Label(header,
                  text="Análisis de señales y sistemas de tiempo continuo y discreto",
                  style="Subtitle.TLabel").pack(anchor="w", pady=(4, 0))

    def _crear_controles(self):
        contenedor = ttk.Frame(self.raiz, style="App.TFrame", padding=(16, 14, 16, 8))
        contenedor.pack(fill=tk.X)
        tarjeta = ttk.Frame(contenedor, style="Card.TFrame", padding=14)
        tarjeta.pack(fill=tk.X)
        ttk.Label(tarjeta, text="CONFIGURACIÓN DE LA SIMULACIÓN",
                  style="Section.TLabel").grid(row=0, column=0, columnspan=8, sticky="w", pady=(0, 10))

        self.tipo = tk.StringVar(value="Continuo")
        self.senal = tk.StringVar(value="Señal A")
        self.sistema = tk.StringVar(value="Sistema A")
        self.amplitud = tk.StringVar(value="1")
        self.parametro = tk.StringVar(value="1")

        campos = [
            ("Dominio", self.tipo, ["Continuo", "Discreto"], 0),
            ("Señal de entrada", self.senal, ["Señal A", "Señal B"], 2),
            ("Sistema", self.sistema, ["Sistema A", "Sistema B"], 4),
        ]
        for etiqueta, variable, opciones, columna in campos:
            ttk.Label(tarjeta, text=etiqueta, style="Normal.TLabel").grid(
                row=1, column=columna, sticky="w", padx=(0, 8))
            combo = ttk.Combobox(tarjeta, textvariable=variable, values=opciones,
                                 state="readonly", width=17)
            combo.grid(row=2, column=columna, sticky="ew", padx=(0, 16), pady=(4, 0))
            if etiqueta == "Señal de entrada":
                self.combo_senal = combo
            elif etiqueta == "Sistema":
                self.combo_sistema = combo

        ttk.Label(tarjeta, text="Amplitud A", style="Normal.TLabel").grid(row=1, column=6, sticky="w")
        self.entrada_amplitud = ttk.Entry(tarjeta, textvariable=self.amplitud, width=10)
        self.entrada_amplitud.grid(row=2, column=6, sticky="ew", padx=(0, 12), pady=(4, 0))
        ttk.Label(tarjeta, text="λ o frecuencia f₀", style="Normal.TLabel").grid(row=1, column=7, sticky="w")
        self.entrada_parametro = ttk.Entry(tarjeta, textvariable=self.parametro, width=10)
        self.entrada_parametro.grid(row=2, column=7, sticky="ew", pady=(4, 0))

        self.boton_simular = ttk.Button(tarjeta, text="▶  SIMULAR", style="Accent.TButton",
                                        command=self.simular)
        self.boton_simular.grid(row=3, column=0, columnspan=8, sticky="e", pady=(14, 0))
        for col in (0, 2, 4, 6, 7):
            tarjeta.columnconfigure(col, weight=1)

    def _crear_panel_resultados(self):
        zona = ttk.Frame(self.raiz, style="App.TFrame", padding=(16, 4, 16, 14))
        zona.pack(fill=tk.BOTH, expand=True)
        self.info = tk.StringVar(value="Seleccione las opciones y presione Simular.")
        ttk.Label(zona, textvariable=self.info, style="Info.TLabel",
                  justify=tk.LEFT, wraplength=1180).pack(fill=tk.X, pady=(0, 10))
        tarjeta = ttk.Frame(zona, style="Card.TFrame", padding=8)
        tarjeta.pack(fill=tk.BOTH, expand=True)
        self.figura = Figure(figsize=(12, 7), dpi=100, facecolor="white")
        self.canvas = FigureCanvasTkAgg(self.figura, master=tarjeta)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def actualizar_opciones(self, *_):
        if self.tipo.get() == "Continuo":
            senales, sistemas = ["Señal A", "Señal B"], ["Sistema A", "Sistema B"]
        else:
            senales, sistemas = ["Señal C", "Señal D"], ["Sistema C", "Sistema D"]
        self.combo_senal["values"] = senales
        self.combo_sistema["values"] = sistemas
        if self.senal.get() not in senales:
            self.senal.set(senales[0])
        if self.sistema.get() not in sistemas:
            self.sistema.set(sistemas[0])
        self.actualizar_parametros()

    def actualizar_parametros(self, *_):
        es_a = self.tipo.get() == "Continuo" and self.senal.get() == "Señal A"
        estado = "normal" if es_a else "disabled"
        self.entrada_amplitud.configure(state=estado)
        self.entrada_parametro.configure(state="normal" if self.tipo.get() == "Continuo" else "disabled")
       

    def simular(self):
        try:
            self.figura.clear()
            if self.tipo.get() == "Continuo":
                self.simular_continuo()
            else:
                self.simular_discreto()
            self.figura.tight_layout(pad=2.2)
            self.canvas.draw_idle()

            
        except (ValueError, ZeroDivisionError, FloatingPointError) as error:
            messagebox.showerror("Datos no válidos", str(error))
        except Exception as error:
            messagebox.showerror("Error de simulación", f"No se pudo completar el cálculo:\n{error}")
    

    def _mostrar_analisis(self, nombre):
        estable, detalle = estabilidad_sistema(nombre)
        self.info.set(
            f"{nombre}   |   ROC: {roc_sistema(nombre)}\n"
            f"Causalidad: {causalidad_sistema(nombre)}\n"
            f"Estabilidad: {'ESTABLE' if estable else 'INESTABLE'} — {detalle}"
        )

    def simular_continuo(self):
        t = np.linspace(-1, 8, 1801)
        parametro = float(self.parametro.get())
        amplitud = float(self.amplitud.get())
        if not np.isfinite(parametro) or parametro <= 0:
            raise ValueError("λ o f₀ debe ser un número positivo.")
        if not np.isfinite(amplitud) or amplitud <= 0:
            raise ValueError("La amplitud A debe ser un número positivo.")

        x = senal_a(t, amplitud, parametro) if self.senal.get() == "Señal A" else senal_b(t, parametro)
        if self.sistema.get() == "Sistema A":
            h, polos, ceros = sistema_a(t), *polos_ceros_continuos_sistema_a()
        else:
            h, polos, ceros = sistema_b(t), *polos_ceros_continuos_sistema_b()
        ty, y = salida_continua(t, x, h)

        ax1, ax2, ax3, ax4 = [self.figura.add_subplot(221 + i) for i in range(4)]
        graficar_senal_continua(ax1, t, x, "Señal de entrada x(t)")
        graficar_senal_continua(ax2, ty, y, "Señal de salida y(t)")
        graficar_polos_ceros(ax3, polos, ceros,self.sistema.get(),"Continuo")
        omega = np.linspace(0, 30, 500)
        H = respuesta_frecuencia_continua(self.sistema.get(), omega)
        graficar_respuesta_frecuencia(ax4, omega, H, "Respuesta en frecuencia |H(jω)|")
        self._mostrar_analisis(self.sistema.get())

    def simular_discreto(self):
        if self.senal.get() == "Señal C":
            n_x, x = senal_c()
        else:
            n_x, x = senal_d()
        if self.sistema.get() == "Sistema C":
            n_h = np.arange(-30, 31)
            h = sistema_c(n_h)
            polos, ceros = polos_ceros_discretos_sistema_c()
        else:
            n_h = np.arange(-60, 1)
            h = sistema_d_anticausal(n_h)
            polos, ceros = polos_ceros_discretos_sistema_d()
        ny, y = salida_discreta(n_x, x, n_h, h)

        ax1, ax2, ax3, ax4 = [self.figura.add_subplot(221 + i) for i in range(4)]
        graficar_senal_discreta(ax1, n_x, x, "Señal de entrada x[n]")
        graficar_senal_discreta(ax2, ny, y, "Salida aproximada y[n]")
        graficar_polos_ceros(ax3, polos, ceros,self.sistema.get(),"Discreto")
        ax4.set_title("Respuesta en frecuencia")
        ax4.text(0.5, 0.5,
                 "No existe respuesta en frecuencia\nporque el círculo unitario no está\ncontenido en la ROC.",
                 ha="center", va="center", transform=ax4.transAxes)
        ax4.set_axis_off()
        self._mostrar_analisis(self.sistema.get())


def iniciar_aplicacion():
    raiz = tk.Tk()
    Aplicacion(raiz)
    raiz.mainloop()