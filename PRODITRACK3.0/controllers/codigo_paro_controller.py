# controllers/codigo_paro_controller.py
from models.codigo_paro_model import CodigoParoModel
from views.codigo_paro_view import CodigoParoView
import tkinter.messagebox as msgbox
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
import openpyxl

class CodigoParoController:
    def __init__(self, root):
        self.model = CodigoParoModel()
        self.view = CodigoParoView(root)

        # Vincular eventos
        self.view.bind_events(self.add_codigo_paro, self.delete_codigo_paro, self.export_to_pdf, self.export_to_excel)

        self.refresh_view()

    def add_codigo_paro(self):
        data = self.view.get_codigo_paro_data()

        if not data['codigo']:
            self.view.show_message("Error", "El código es obligatorio", "error")
            return
        if not data['descripcion']:
            self.view.show_message("Error", "La descripción es obligatoria", "error")
            return

        success = self.model.add_codigo_paro(data['codigo'], data['descripcion'])
        if success:
            self.view.show_message("Éxito", "Código agregado correctamente")
            self.view.clear_fields()
            self.refresh_view()
        else:
            self.view.show_message("Error", "No se pudo agregar el código", "error")

    def delete_codigo_paro(self):
        codigo_id = self.view.get_selected_codigo_paro_id()
        if codigo_id is None:
            self.view.show_message("Advertencia", "Selecciona un código para eliminar", "warning")
            return

        c = self.model.get_codigo_paro_by_id(codigo_id)
        if c:
            confirm = msgbox.askyesno("Confirmar", f"¿Desactivar código '{c['codigo']}'?")
            if confirm:
                self.model.delete_codigo_paro(codigo_id)
                self.view.show_message("Éxito", "Código desactivado correctamente")
                self.refresh_view()

    def refresh_view(self):
        codigos = self.model.get_all_codigos_paro()
        self.view.update_codigo_paro_list(codigos)

    def export_to_pdf(self):
        """Generar un PDF con la lista de códigos de paro."""
        codigos = self.model.get_all_codigos_paro()
        if not codigos:
            self.view.show_message("Aviso", "No hay datos para exportar", "warning")
            return

        doc = SimpleDocTemplate("codigos_paro.pdf", pagesize=letter)
        elements = []
        styles = getSampleStyleSheet()

        elements.append(Paragraph("Reporte de Códigos de Paro", styles['Title']))
        elements.append(Spacer(1, 12))

        data = [["ID", "Código", "Descripción", "Activo"]]
        for c in codigos:
            data.append([c['id_codigo'], c['codigo'], c['descripcion'], "Sí" if c['activo'] else "No"])

        table = Table(data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.gray),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige)
        ]))

        elements.append(table)
        doc.build(elements)
        self.view.show_message("Éxito", "PDF generado correctamente.")

    def export_to_excel(self):
        """Generar un archivo Excel con la lista de códigos de paro."""
        codigos = self.model.get_all_codigos_paro()
        if not codigos:
            self.view.show_message("Aviso", "No hay datos para exportar", "warning")
            return

        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Códigos de Paro"

        ws.append(["ID", "Código", "Descripción", "Activo"])
        for c in codigos:
            ws.append([c['id_codigo'], c['codigo'], c['descripcion'], "Sí" if c['activo'] else "No"])

        wb.save("codigos_paro.xlsx")
        self.view.show_message("Éxito", "Excel generado correctamente.")
