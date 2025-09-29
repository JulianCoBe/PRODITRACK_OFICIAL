# controllers/maquina_controller.py
from models.maquina_model import MaquinaModel
from views.maquina_view import MaquinaView
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
import openpyxl
import tkinter.messagebox as msgbox

class MaquinaController:
    def __init__(self, root):
        self.model = MaquinaModel()
        self.view = MaquinaView(root)

        self.view.bind_events(
            self.add_maquina,
            self.delete_maquina,
            self.export_to_pdf,
            self.export_to_excel
        )

        self.refresh_view()

    def add_maquina(self):
        data = self.view.get_maquina_data()

        if not data['codigo_maquina']:
            self.view.show_message("Error", "El código de máquina es obligatorio", "error")
            return
        if not data['nombre_maquina']:
            self.view.show_message("Error", "El nombre es obligatorio", "error")
            return
        if not data['descripcion']:
            self.view.show_message("Error", "La descripción es obligatoria", "error")
            return

        success = self.model.add_maquina(
            data['codigo_maquina'],
            data['nombre_maquina'],
            data['descripcion']
        )

        if success:
            self.view.show_message("Éxito", "Máquina agregada correctamente")
            self.view.clear_fields()
            self.refresh_view()
        else:
            self.view.show_message("Error", "No se pudo agregar la máquina", "error")

    def delete_maquina(self):
        maquina_id = self.view.get_selected_maquina_id()
        if maquina_id is None:
            self.view.show_message("Advertencia", "Selecciona una máquina para eliminar", "warning")
            return

        m = self.model.get_maquina_by_id(maquina_id)
        if m:
            confirm = msgbox.askyesno("Confirmar", f"¿Desactivar máquina '{m['codigo_maquina']}'?")
            if confirm:
                self.model.delete_maquina(maquina_id)
                self.view.show_message("Éxito", "Máquina desactivada correctamente")
                self.refresh_view()

    def refresh_view(self):
        maquinas = self.model.get_all_maquinas()
        self.view.update_maquina_list(maquinas)

    # === EXPORTACIÓN A PDF Y EXCEL ===
    def export_to_pdf(self):
        maquinas = self.model.get_all_maquinas()
        if not maquinas:
            self.view.show_message("Advertencia", "No hay datos para exportar", "warning")
            return

        doc = SimpleDocTemplate("maquinas.pdf", pagesize=letter)
        data = [["ID", "Código", "Nombre", "Descripción", "Activo"]]

        for m in maquinas:
            data.append([
                m['id_maquina'],
                m['codigo_maquina'],
                m['nombre_maquina'],
                m['descripcion'],
                "Sí" if m['activo'] else "No"
            ])

        table = Table(data)
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
            ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ]))

        doc.build([Paragraph("Reporte de Máquinas", None), Spacer(1, 12), table])
        self.view.show_message("Éxito", "Máquinas exportadas a PDF correctamente")

    def export_to_excel(self):
        maquinas = self.model.get_all_maquinas()
        if not maquinas:
            self.view.show_message("Advertencia", "No hay datos para exportar", "warning")
            return

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Máquinas"

        headers = ["ID", "Código", "Nombre", "Descripción", "Activo"]
        ws.append(headers)

        for m in maquinas:
            ws.append([
                m['id_maquina'],
                m['codigo_maquina'],
                m['nombre_maquina'],
                m['descripcion'],
                "Sí" if m['activo'] else "No"
            ])

        wb.save("maquinas.xlsx")
        self.view.show_message("Éxito", "Máquinas exportadas a Excel correctamente")
