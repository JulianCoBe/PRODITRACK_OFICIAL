# controllers/formador_controller.py
from models.formador_model import FormadorModel
from views.formador_view import FormadorView
import tkinter.messagebox as msgbox
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
import openpyxl

class FormadorController:
    def __init__(self, root):
        self.model = FormadorModel()
        self.view = FormadorView(root)
        self.view.bind_events(self.add_formador, self.delete_formador, self.export_to_pdf, self.export_to_excel)
        self.refresh_view()

    def add_formador(self):
        data = self.view.get_formador_data()
        if not data['nombre']:
            self.view.show_message("Error", "El nombre es obligatorio", "error")
            return
        if not data['id_operario']:
            self.view.show_message("Error", "El ID Operario es obligatorio", "error")
            return
        if not data['turno']:
            self.view.show_message("Error", "El turno es obligatorio", "error")
            return

        success = self.model.add_formador(data['nombre'], data['id_operario'], data['turno'], data['imagen'])
        if success:
            self.view.show_message("Éxito", "Formador agregado correctamente")
            self.view.clear_fields()
            self.refresh_view()
        else:
            self.view.show_message("Error", "No se pudo agregar el formador", "error")

    def delete_formador(self):
        formador_id = self.view.get_selected_formador_id()
        if formador_id is None:
            self.view.show_message("Advertencia", "Selecciona un formador", "warning")
            return
        f = self.model.get_formador_by_id(formador_id)
        if f:
            confirm = msgbox.askyesno("Confirmar", f"¿Desactivar formador '{f['nombre']}'?")
            if confirm:
                self.model.delete_formador(formador_id)
                self.view.show_message("Éxito", "Formador desactivado correctamente")
                self.refresh_view()

    def refresh_view(self):
        self.view.update_formador_list(self.model.get_all_formadores())

    def export_to_pdf(self):
        data = [["ID", "Nombre", "ID Operario", "Turno", "Imagen", "Activo"]]
        for f in self.model.get_all_formadores():
            data.append([f['id_formador'], f['nombre'], f['id_operario'], f['turno'], f['imagen'], "Sí" if f['activo'] else "No"])
        pdf = SimpleDocTemplate("formadores.pdf", pagesize=letter)
        table = Table(data)
        table.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 1, colors.black), ('BACKGROUND', (0,0), (-1,0), colors.lightgrey)]))
        pdf.build([Paragraph("Reporte de Formadores", None), Spacer(1, 12), table])
        self.view.show_message("Éxito", "Exportado a formadores.pdf")

    def export_to_excel(self):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["ID", "Nombre", "ID Operario", "Turno", "Imagen", "Activo"])
        for f in self.model.get_all_formadores():
            ws.append([f['id_formador'], f['nombre'], f['id_operario'], f['turno'], f['imagen'], "Sí" if f['activo'] else "No"])
        wb.save("formadores.xlsx")
        self.view.show_message("Éxito", "Exportado a formadores.xlsx")
