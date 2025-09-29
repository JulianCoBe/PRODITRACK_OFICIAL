# controllers/user_controller.py
from models.user_model import UserModel
from views.user_view import UserView
import tkinter.messagebox as msgbox
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
import openpyxl

class UserController:
    def __init__(self, root):
        self.model = UserModel()
        self.view = UserView(root)
        self.view.bind_events(self.add_user, self.delete_user, self.export_to_pdf, self.export_to_excel)
        self.refresh_view()

    def add_user(self):
        data = self.view.get_user_data()
        if not data['name']:
            self.view.show_message("Error", "El nombre es obligatorio", "error")
            return
        if not data['id_operario']:
            self.view.show_message("Error", "El ID Operario es obligatorio", "error")
            return
        if not data['rol']:
            self.view.show_message("Error", "El rol es obligatorio", "error")
            return
        if not data['contraseña']:
            self.view.show_message("Error", "La contraseña es obligatoria", "error")
            return

        success = self.model.add_user(data['name'], data['id_operario'], data['rol'], data['contraseña'], data['imagen'])
        if success:
            self.view.show_message("Éxito", "Usuario agregado correctamente")
            self.view.clear_fields()
            self.refresh_view()
        else:
            self.view.show_message("Error", "No se pudo agregar el usuario", "error")

    def delete_user(self):
        user_id = self.view.get_selected_user_id()
        if user_id is None:
            self.view.show_message("Advertencia", "Selecciona un usuario", "warning")
            return
        u = self.model.get_user_by_id(user_id)
        if u:
            confirm = msgbox.askyesno("Confirmar", f"¿Desactivar usuario '{u['name']}'?")
            if confirm:
                self.model.delete_user(user_id)
                self.view.show_message("Éxito", "Usuario desactivado correctamente")
                self.refresh_view()

    def refresh_view(self):
        self.view.update_user_list(self.model.get_all_users())

    def export_to_pdf(self):
        """Exportar usuarios a PDF"""
        data = [["ID", "Nombre", "ID Operario", "Rol", "Contraseña", "Imagen", "Activo"]]
        for u in self.model.get_all_users():
            data.append([u['id_usuario'], u['name'], u['id_operario'], u['rol'], u['contraseña'], u['imagen'], "Sí" if u['activo'] else "No"])
        pdf = SimpleDocTemplate("usuarios.pdf", pagesize=letter)
        table = Table(data)
        table.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 1, colors.black), ('BACKGROUND', (0,0), (-1,0), colors.lightgrey)]))
        pdf.build([Paragraph("Reporte de Usuarios", None), Spacer(1, 12), table])
        self.view.show_message("Éxito", "Exportado a usuarios.pdf")

    def export_to_excel(self):
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.append(["ID", "Nombre", "ID Operario", "Rol", "Contraseña", "Imagen", "Activo"])
        for u in self.model.get_all_users():
            ws.append([u['id_usuario'], u['name'], u['id_operario'], u['rol'], u['contraseña'], u['imagen'], "Sí" if u['activo'] else "No"])
        wb.save("usuarios.xlsx")
        self.view.show_message("Éxito", "Exportado a usuarios.xlsx")
