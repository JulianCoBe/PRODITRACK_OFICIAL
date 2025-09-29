# controllers/produccion_controller.py
from models.produccion_model import ProduccionModel
from views.produccion_view import ProduccionView
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
import openpyxl

class ProduccionController:
    def __init__(self, root):
        self.model = ProduccionModel()
        self.view = ProduccionView(root)

        self.view.bind_events(self.add_produccion, self.delete_produccion, self.export_pdf, self.export_excel)
        self.refresh_view()

    def add_produccion(self):
        data = self.view.get_produccion_data()

        if not data['fecha'] or not data['turno'] or not data['maquina']:
            self.view.show_message("Error", "Todos los campos son obligatorios", "error")
            return

        self.model.add_produccion(
            data['fecha'],
            data['turno'],
            data['maquina'],
            data['cantidad_buenas'],
            data['cantidad_malas']
        )
        self.view.show_message("Éxito", "Producción agregada correctamente")
        self.view.clear_fields()
        self.refresh_view()

    def delete_produccion(self):
        produccion_id = self.view.get_selected_produccion_id()
        if produccion_id is None:
            self.view.show_message("Advertencia", "Selecciona un registro para desactivar", "warning")
            return
        self.model.delete_produccion(produccion_id)
        self.view.show_message("Éxito", "Registro desactivado")
        self.refresh_view()

    def refresh_view(self):
        producciones = self.model.get_all_producciones()
        self.view.update_produccion_list(producciones)

    def export_pdf(self):
        data = [["ID", "Fecha", "Turno", "Máquina", "Buenas", "Malas", "Activo"]]
        for p in self.model.get_all_producciones():
            data.append([p['id_produccion'], p['fecha'], p['turno'], p['maquina'], p['cantidad_buenas'], p['cantidad_malas'], "Sí" if p['activo'] else "No"])

        pdf = SimpleDocTemplate("produccion.pdf", pagesize=letter)
        table = Table(data)
        table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.gray),
                                   ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
                                   ("GRID", (0, 0), (-1, -1), 1, colors.black)]))
        pdf.build([Paragraph("Reporte de Producción", None), Spacer(1, 12), table])
        self.view.show_message("Éxito", "PDF exportado correctamente")

    def export_excel(self):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Producción"
        ws.append(["ID", "Fecha", "Turno", "Máquina", "Buenas", "Malas", "Activo"])
        for p in self.model.get_all_producciones():
            ws.append([p['id_produccion'], p['fecha'], p['turno'], p['maquina'], p['cantidad_buenas'], p['cantidad_malas'], "Sí" if p['activo'] else "No"])
        wb.save("produccion.xlsx")
        self.view.show_message("Éxito", "Excel exportado correctamente")
