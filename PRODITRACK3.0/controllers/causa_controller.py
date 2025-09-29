# controllers/causa_controller.py
from models.causa_model import CausaModel
from views.causa_view import CausaView
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
import openpyxl
import tkinter.messagebox as msgbox

class CausaController:
    def __init__(self, root):
        self.model = CausaModel()
        self.view = CausaView(root)

        self.view.bind_events(
            self.add_causa,
            self.delete_causa,
            self.export_to_pdf,
            self.export_to_excel
        )

        self.refresh_view()

    def add_causa(self):
        data = self.view.get_causa_data()

        if not data['codigo_causa']:
            self.view.show_message("Error", "El código de causa es obligatorio", "error")
            return
        if not data['descripcion']:
            self.view.show_message("Error", "La descripción es obligatoria", "error")
            return

        success = self.model.add_causa(data['codigo_causa'], data['descripcion'])

        if success:
            self.view.show_message("Éxito", "Causa agregada correctamente")
            self.view.clear_fields()
            self.refresh_view()
        else:
            self.view.show_message("Error", "No se pudo agregar la causa", "error")

    def delete_causa(self):
        causa_id = self.view.get_selected_causa_id()
        if causa_id is None:
            self.view.show_message("Advertencia", "Selecciona una causa para eliminar", "warning")
            return

        c = self.model.get_causa_by_id(causa_id)
        if c:
            confirm = msgbox.askyesno("Confirmar", f"¿Desactivar causa '{c['codigo_causa']}'?")
            if confirm:
                self.model.delete_causa(causa_id)
                self.view.show_message("Éxito", "Causa desactivada correctamente")
                self.refresh_view()

    def refresh_view(self):
        causas = self.model.get_all_causas()
        self.view.update_causa_list(causas)

    # === EXPORTACIÓN A PDF Y EXCEL ===
    def export_to_pdf(self):
        causas = self.model.get_all_causas()
        if not causas:
            self.view.show_message("Advertencia", "No hay datos para exportar", "warning")
            return

        doc = SimpleDocTemplate("causas.pdf", pagesize=letter)
        data = [["ID", "Código", "Descripción", "Activo"]]

        for c in causas:
            data.append([
                c['id_causa'],
                c['codigo_causa'],
                c['descripcion'],
                "Sí" if c['activo'] else "No"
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

        doc.build([Paragraph("Reporte de Causas", None), Spacer(1, 12), table])
        self.view.show_message("Éxito", "Causas exportadas a PDF correctamente")

    def export_to_excel(self):
        causas = self.model.get_all_causas()
        if not causas:
            self.view.show_message("Advertencia", "No hay datos para exportar", "warning")
            return

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Causas"

        headers = ["ID", "Código", "Descripción", "Activo"]
        ws.append(headers)

        for c in causas:
            ws.append([
                c['id_causa'],
                c['codigo_causa'],
                c['descripcion'],
                "Sí" if c['activo'] else "No"
            ])

        wb.save("causas.xlsx")
        self.view.show_message("Éxito", "Causas exportadas a Excel correctamente")
