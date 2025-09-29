# views/turno_view.py
import tkinter as tk
from tkinter import ttk, messagebox

class TurnoView:
    def __init__(self, root):
        self.root = root
        self.nombre_var = tk.StringVar()
        self.descripcion_var = tk.StringVar()

        self.setup_styles()
        self.setup_ui()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background="#f9f9f9")
        style.configure("TLabel", background="#f9f9f9", font=("Segoe UI", 10))
        style.configure("TEntry", padding=5)
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=6)
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))
        style.configure("Treeview", rowheight=25)

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        ttk.Label(main_frame, text="Nombre Turno:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.nombre_entry = ttk.Entry(main_frame, textvariable=self.nombre_var, width=30)
        self.nombre_entry.grid(row=0, column=1, pady=5, padx=10)

        ttk.Label(main_frame, text="Descripción:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.descripcion_entry = ttk.Entry(main_frame, textvariable=self.descripcion_var, width=30)
        self.descripcion_entry.grid(row=1, column=1, pady=5, padx=10)

        ttk.Separator(main_frame, orient='horizontal').grid(row=2, column=0, columnspan=2, sticky="ew", pady=10)

        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=10)

        self.add_button = ttk.Button(button_frame, text="➕ Agregar Turno")
        self.add_button.pack(side=tk.LEFT, padx=5)

        self.delete_button = ttk.Button(button_frame, text="🗑 Desactivar Turno")
        self.delete_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = ttk.Button(button_frame, text="🧹 Limpiar", command=self.clear_fields)
        self.clear_button.pack(side=tk.LEFT, padx=5)

        self.export_pdf_button = ttk.Button(button_frame, text="📄 Exportar PDF")
        self.export_pdf_button.pack(side=tk.LEFT, padx=5)

        self.export_excel_button = ttk.Button(button_frame, text="📊 Exportar Excel")
        self.export_excel_button.pack(side=tk.LEFT, padx=5)

        ttk.Label(main_frame, text="Lista de Turnos:", font=("Segoe UI", 10, "bold")).grid(row=4, column=0, sticky=tk.W, pady=(20, 5))

        columns = ('ID', 'Nombre', 'Descripción', 'Activo')
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=8)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")
        self.tree.grid(row=5, column=0, columnspan=2, pady=5, sticky=(tk.W, tk.E))

        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.grid(row=5, column=2, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=scrollbar.set)

    def clear_fields(self):
        self.nombre_var.set("")
        self.descripcion_var.set("")

    def get_turno_data(self):
        return {
            'nombre_turno': self.nombre_var.get().strip(),
            'descripcion': self.descripcion_var.get().strip()
        }

    def update_turno_list(self, turnos):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for t in turnos:
            self.tree.insert('', tk.END, values=(t['id_turno'], t['nombre_turno'], t['descripcion'], "Sí" if t['activo'] else "No"))

    def get_selected_turno_id(self):
        selection = self.tree.selection()
        if selection:
            item = self.tree.item(selection[0])
            return int(item['values'][0])
        return None

    def show_message(self, title, message, type_msg="info"):
        if type_msg == "error":
            messagebox.showerror(title, message)
        elif type_msg == "warning":
            messagebox.showwarning(title, message)
        else:
            messagebox.showinfo(title, message)

    def bind_events(self, add_command, delete_command, export_pdf_command, export_excel_command):
        self.add_button.config(command=add_command)
        self.delete_button.config(command=delete_command)
        self.export_pdf_button.config(command=export_pdf_command)
        self.export_excel_button.config(command=export_excel_command)
