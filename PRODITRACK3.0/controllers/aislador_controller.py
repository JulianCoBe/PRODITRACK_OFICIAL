# controllers/aislador_controller.py
from models.aislador_model import AisladorModel
from views.aislador_view import AisladorView
import tkinter.messagebox as msgbox
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
import openpyxl

class AisladorController:
    def __init__(self, root):
        self.model = AisladorModel()
        self.view = AisladorView(root)
        self.view.bind_events(self.add_aislador, self.delete_aislador, self.export_to_pdf, self.export_to_excel)
        self.refresh_view()

    def add_aislador(self):
        data = self.view.get_aislador_data()
        if not data['codigo']:
            self.view.show_message("Error", "El código es obligatorio", "error")
            return
        if not data['descripcion']:
            self.view.show_message("Error", "La descripción es obligatoria", "error")
            return

        success = self.model.add_aislador(data['codigo'], data['descripcion'])
        if success:
            self.view.show_message("Éxito", "Aislador agregado correctamente")
            self.view.clear_fields()
            self.refresh_view()
        else:
            self.view.show_message("Error", "No se pudo agregar el aislador", "error")

    def delete_aislador(self):
        aislador_id = self.view.get_selected_aislador_id()
        if aislador_id is None:
            self.view.show_message("Advertencia", "Selecciona un aislador", "warning")
            return
        a = self.model.get_aislador_by_id(aislador_id)
        if a:
            confirm = msgbox.askyesno("Confirmar", f"¿Desactivar aislador '{a['codigo']}'?")
            if confirm:
                self.model.delete_aislador(aislador_id)
                self.view.show_message("Éxito", "Aislador desactivado correctamente")
                self.refresh_view()

    def refresh_view(self):
        self.view.update_aislador_list(self.model.get_all_aisladores())

    def export_to_pdf(self):
        """Exportar aisladores a PDF con bordes."""
        data = [["ID", "Código", "Descripción", "Activo"]]
        for a in self.model.get_all_aisladores():
            data.append([a['id_aislador'], a['codigo'], a['descripcion'], "Sí" if a['activo'] else "No"])

        pdf = SimpleDocTemplate("aisladores.pdf", pagesize=letter)
        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),  # ✅ BORDES
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ]))
        pdf.build([Paragraph("Reporte de Aisladores", None), Spacer(1, 12), table])
        self.view.show_message("Éxito", "Exportado a aisladores.pdf")

    def export_to_excel(self):
        """Exportar aisladores a Excel."""
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["ID", "Código", "Descripción", "Activo"])
        for a in self.model.get_all_aisladores():
            ws.append([a['id_aislador'], a['codigo'], a['descripcion'], "Sí" if a['activo'] else "No"])
        wb.save("aisladores.xlsx")
        self.view.show_message("Éxito", "Exportado a aisladores.xlsx")
