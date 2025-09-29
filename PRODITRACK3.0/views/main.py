import tkinter as tk
from tkinter import ttk

# Importar los controladores
from controllers.user_controller import UserController
from controllers.formador_controller import FormadorController
from controllers.maquina_controller import MaquinaController
from controllers.causa_controller import CausaController
from controllers.codigo_paro_controller import CodigoParoController
from controllers.produccion_controller import ProduccionController


class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PRODITRACK 3.0")
        self.root.geometry("1000x600")

        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True)

        self.create_user_tab()
        self.create_formador_tab()
        self.create_maquina_tab()
        self.create_causa_tab()
        self.create_codigo_paro_tab()
        self.create_produccion_tab()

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


if __name__ == "__main__":
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()
