# models/formador_model.py
class FormadorModel:
    def __init__(self):
        # Lista que simula los registros de la tabla
        self.formadores = []
        self.next_id = 1  # simulación de AUTO_INCREMENT

    def add_formador(self, nombre, id_operario, turno, imagen):
        """Agregar un formador (simula INSERT en DB)."""
        if nombre and id_operario and turno:
            formador = {
                'id_formador': self.next_id,
                'nombre': nombre,
                'id_operario': id_operario,
                'turno': turno,
                'imagen': imagen,
                'activo': True
            }
            self.formadores.append(formador)
            self.next_id += 1
            return True
        return False

    def get_all_formadores(self):
        """Obtener todos los formadores activos (simula SELECT ... WHERE activo=TRUE)."""
        return [f for f in self.formadores if f['activo']]

    def delete_formador(self, formador_id):
        """Desactivar un formador (simula UPDATE ... SET activo=FALSE)."""
        for f in self.formadores:
            if f['id_formador'] == formador_id:
                f['activo'] = False
                return True
        return False

    def get_formador_by_id(self, formador_id):
        """Obtener un formador específico por ID."""
        for f in self.formadores:
            if f['id_formador'] == formador_id:
                return f
        return None
