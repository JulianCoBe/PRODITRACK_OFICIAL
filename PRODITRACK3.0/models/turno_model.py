# models/turno_model.py
class TurnoModel:
    def __init__(self):
        self.turnos = []
        self.next_id = 1

    def add_turno(self, nombre_turno, descripcion):
        """Agregar un turno (simula INSERT)."""
        if nombre_turno and descripcion:
            turno = {
                'id_turno': self.next_id,
                'nombre_turno': nombre_turno,
                'descripcion': descripcion,
                'activo': True
            }
            self.turnos.append(turno)
            self.next_id += 1
            return True
        return False

    def get_all_turnos(self):
        """Obtener turnos activos."""
        return [t for t in self.turnos if t['activo']]

    def delete_turno(self, turno_id):
        """Desactivar turno."""
        for t in self.turnos:
            if t['id_turno'] == turno_id:
                t['activo'] = False
                return True
        return False

    def get_turno_by_id(self, turno_id):
        for t in self.turnos:
            if t['id_turno'] == turno_id:
                return t
        return None
