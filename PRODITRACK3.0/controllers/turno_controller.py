# controllers/turno_controller.py
from models.turno_model import TurnoModel
from views.turno_view import TurnoView
import tkinter.messagebox as msgbox
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
import openpyxl

class TurnoController:
    def __init__(self, root):
        self.model = TurnoModel()
        self.view = TurnoView(root)
        self.view.bind_events(self.add_turno, self.delete_turno, self.export_to_pdf, self.export_to_excel)
        self.refresh_view()

    def add_turno(self):
        data = self.view.get_turno_data()
        if not data['nombre_turno']:
            self.view.show_message("Error", "El nombre es obligatorio", "error")
            return
        if not data['descripcion']:
            self.view.show_message("Error", "La descripción es obligatoria", "error")
            return

        success = self.model.add_turno(data['nombre_turno'], data['descripcion'])
        if success:
            self.view.show_message("Éxito", "Turno agregado correctamente")
            self.view.clear_fields()
            self.refresh_view()
        else:
            self.view.show_message("Error", "No se pudo agregar el turno", "error")

    def delete_turno(self):
        turno_id = self.view.get_selected_turno_id()
        if turno_id is None:
            self.view.show_message("Advertencia", "Selecciona un turno", "warning")
            return
        t = self.model.get_turno_by_id(turno_id)
        if t:
            confirm = msgbox.askyesno("Confirmar", f"¿Desactivar turno '{t['nombre_turno']}'?")
            if confirm:
                self.model.delete_turno(turno_id)
                self.view.show_message("Éxito", "Turno desactivado correctamente")
                self.refresh_view()

    def refresh_view(self):
        self.view.update_turno_list(self.model.get_all_turnos())

    def export_to_pdf(self):
        """Exportar turnos a PDF."""
        data = [["ID", "Nombre", "Descripción", "Activo"]]
        for t in self.model.get_all_turnos():
            data.append([t['id_turno'], t['nombre_turno'], t['descripcion'], "Sí" if t['activo'] else "No"])
        pdf = SimpleDocTemplate("turnos.pdf", pagesize=letter)
        table = Table(data)
        table.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.grey)]))
        pdf.build([Paragraph("Reporte de Turnos", None), Spacer(1, 12), table])
        self.view.show_message("Éxito", "Exportado a turnos.pdf")

    def export_to_excel(self):
        """Exportar turnos a Excel."""
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["ID", "Nombre", "Descripción", "Activo"])
        for t in self.model.get_all_turnos():
            ws.append([t['id_turno'], t['nombre_turno'], t['descripcion'], "Sí" if t['activo'] else "No"])
        wb.save("turnos.xlsx")
        self.view.show_message("Éxito", "Exportado a turnos.xlsx")
