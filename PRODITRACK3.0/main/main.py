# main.py - PUNTO DE ENTRADA PRINCIPAL
import tkinter as tk
from tkinter import ttk

# Importar los controladores desde la carpeta controllers
from controllers.user_controller import UserController
from controllers.formador_controller import FormadorController
from controllers.maquina_controller import MaquinaController
from controllers.causa_controller import CausaController
from controllers.codigo_paro_controller import CodigoParoController
from controllers.produccion_controller import ProduccionController
from controllers.turno_controller import TurnoController  # ✅ NUEVO IMPORT
from controllers.aislador_controller import AisladorController #este es nuevo
from controllers.produccion_controller import ProduccionController #este es nuevo


class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PRODITRACK 3.0")
        self.root.geometry("1200x700")

        # Notebook para manejar las pestañas
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True)

        # Crear todas las pestañas
        self.create_user_tab()
        self.create_formador_tab()
        self.create_maquina_tab()
        self.create_causa_tab()
        self.create_codigo_paro_tab()
        self.create_produccion_tab()
        self.create_turno_tab()  # ✅ AGREGAR AQUÍ
        """self.create_produccion_tab()"""
        self.create_aislador_tab()  # nueva pestaña

    def create_user_tab(self):
        user_frame = ttk.Frame(self.notebook)
        self.notebook.add(user_frame, text="Usuarios")
        UserController(user_frame)

    def create_formador_tab(self):
        formador_frame = ttk.Frame(self.notebook)
        self.notebook.add(formador_frame, text="Formadores")
        FormadorController(formador_frame)

    def create_maquina_tab(self):
        maquina_frame = ttk.Frame(self.notebook)
        self.notebook.add(maquina_frame, text="Máquinas")
        MaquinaController(maquina_frame)

    def create_causa_tab(self):
        causa_frame = ttk.Frame(self.notebook)
        self.notebook.add(causa_frame, text="Causas")
        CausaController(causa_frame)

    def create_codigo_paro_tab(self):
        codigo_frame = ttk.Frame(self.notebook)
        self.notebook.add(codigo_frame, text="Códigos de Paro")
        CodigoParoController(codigo_frame)

    def create_produccion_tab(self):
        produccion_frame = ttk.Frame(self.notebook)
        self.notebook.add(produccion_frame, text="Producción")
        ProduccionController(produccion_frame)

    def create_turno_tab(self):  # ✅ NUEVO MÉTODO
        turno_frame = ttk.Frame(self.notebook)
        self.notebook.add(turno_frame, text="Turnos")
        TurnoController(turno_frame)

    def create_produccion_tab(self):
        produccion_frame = ttk.Frame(self.notebook)
        self.notebook.add(produccion_frame, text="Producción")
        ProduccionController(produccion_frame)

    def create_aislador_tab(self):
        aislador_frame = ttk.Frame(self.notebook)
        self.notebook.add(aislador_frame, text="Aisladores")
        AisladorController(aislador_frame)


if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()
