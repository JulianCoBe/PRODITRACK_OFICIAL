# models/causa_model.py
class CausaModel:
    def __init__(self):
        self.causas = []
        self.next_id = 1  # Simula AUTO_INCREMENT

    def add_causa(self, codigo_causa, descripcion):
        """Agregar una causa de defecto (simulación de INSERT en DB)."""
        if codigo_causa and descripcion:
            causa = {
                'id_causa': self.next_id,
                'codigo_causa': codigo_causa,
                'descripcion': descripcion,
                'activo': True
            }
            self.causas.append(causa)
            self.next_id += 1
            return True
        return False

    def get_all_causas(self):
        """Obtener todas las causas activas."""
        return [c for c in self.causas if c['activo']]

    def delete_causa(self, causa_id):
        """Desactivar una causa de defecto."""
        for c in self.causas:
            if c['id_causa'] == causa_id:
                c['activo'] = False
                return True
        return False

    def get_causa_by_id(self, causa_id):
        for c in self.causas:
            if c['id_causa'] == causa_id:
                return c
        return None
