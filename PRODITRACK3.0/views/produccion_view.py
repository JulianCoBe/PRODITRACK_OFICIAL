# views/produccion_view.py
import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry  # Para elegir fecha de forma visual

class ProduccionView:
    def __init__(self, root):
        self.root = root

        self.fecha_var = tk.StringVar()
        self.turno_var = tk.StringVar()
        self.maquina_var = tk.StringVar()
        self.cantidad_buenas_var = tk.StringVar()
        self.cantidad_malas_var = tk.StringVar()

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

        ttk.Label(main_frame, text="Fecha:").grid(row=0, column=0, sticky=tk.W, pady=5)
        self.fecha_entry = DateEntry(main_frame, textvariable=self.fecha_var, date_pattern="yyyy-mm-dd", width=27)
        self.fecha_entry.grid(row=0, column=1, pady=5, padx=10)

        ttk.Label(main_frame, text="Turno:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.turno_entry = ttk.Entry(main_frame, textvariable=self.turno_var, width=30)
        self.turno_entry.grid(row=1, column=1, pady=5, padx=10)

        ttk.Label(main_frame, text="Máquina:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.maquina_entry = ttk.Entry(main_frame, textvariable=self.maquina_var, width=30)
        self.maquina_entry.grid(row=2, column=1, pady=5, padx=10)

        ttk.Label(main_frame, text="Cantidad Buenas:").grid(row=3, column=0, sticky=tk.W, pady=5)
        self.cantidad_buenas_entry = ttk.Entry(main_frame, textvariable=self.cantidad_buenas_var, width=30)
        self.cantidad_buenas_entry.grid(row=3, column=1, pady=5, padx=10)

        ttk.Label(main_frame, text="Cantidad Malas:").grid(row=4, column=0, sticky=tk.W, pady=5)
        self.cantidad_malas_entry = ttk.Entry(main_frame, textvariable=self.cantidad_malas_var, width=30)
        self.cantidad_malas_entry.grid(row=4, column=1, pady=5, padx=10)

        ttk.Separator(main_frame, orient='horizontal').grid(row=5, column=0, columnspan=2, sticky="ew", pady=10)

        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=6, column=0, columnspan=2, pady=10)

        self.add_button = ttk.Button(button_frame, text="➕ Agregar Producción")
        self.add_button.pack(side=tk.LEFT, padx=5)

        self.delete_button = ttk.Button(button_frame, text="🗑 Desactivar Producción")
        self.delete_button.pack(side=tk.LEFT, padx=5)

        self.clear_button = ttk.Button(button_frame, text="🧹 Limpiar", command=self.clear_fields)
        self.clear_button.pack(side=tk.LEFT, padx=5)

        self.export_pdf_button = ttk.Button(button_frame, text="📄 Exportar PDF")
        self.export_pdf_button.pack(side=tk.LEFT, padx=5)

        self.export_excel_button = ttk.Button(button_frame, text="📊 Exportar Excel")
        self.export_excel_button.pack(side=tk.LEFT, padx=5)

        ttk.Label(main_frame, text="Lista de Producción:", font=("Segoe UI", 10, "bold")).grid(row=7, column=0, sticky=tk.W, pady=(20, 5))

        columns = ('ID', 'Fecha', 'Turno', 'Máquina', 'Buenas', 'Malas', 'Activo')
        self.tree = ttk.Treeview(main_frame, columns=columns, show='headings', height=8)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=110, anchor="center")
        self.tree.grid(row=8, column=0, columnspan=2, pady=5, sticky=(tk.W, tk.E))

        scrollbar = ttk.Scrollbar(main_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.grid(row=8, column=2, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=scrollbar.set)

    def clear_fields(self):
        self.fecha_var.set("")
        self.turno_var.set("")
        self.maquina_var.set("")
        self.cantidad_buenas_var.set("")
        self.cantidad_malas_var.set("")

    def get_produccion_data(self):
        return {
            'fecha': self.fecha_var.get().strip(),
            'turno': self.turno_var.get().strip(),
            'maquina': self.maquina_var.get().strip(),
            'cantidad_buenas': self.cantidad_buenas_var.get().strip(),
            'cantidad_malas': self.cantidad_malas_var.get().strip()
        }

    def update_produccion_list(self, producciones):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for p in producciones:
            self.tree.insert('', tk.END, values=(
                p['id_produccion'],
                p['fecha'],
                p['turno'],
                p['maquina'],
                p['cantidad_buenas'],
                p['cantidad_malas'],
                "Sí" if p['activo'] else "No"
            ))

    def get_selected_produccion_id(self):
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
