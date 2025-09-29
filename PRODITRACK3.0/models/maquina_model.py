# models/maquina_model.py
class MaquinaModel:
    def __init__(self):
        self.maquinas = []
        self.next_id = 1  # Simula AUTO_INCREMENT

    def add_maquina(self, codigo_maquina, nombre_maquina, descripcion):
        """Agregar una máquina (simulación de INSERT en DB)."""
        if codigo_maquina and nombre_maquina:
            maquina = {
                'id_maquina': self.next_id,
                'codigo_maquina': codigo_maquina,
                'nombre_maquina': nombre_maquina,
                'descripcion': descripcion,
                'activo': True
            }
            self.maquinas.append(maquina)
            self.next_id += 1
            return True
        return False

    def get_all_maquinas(self):
        """Obtener todas las máquinas activas."""
        return [m for m in self.maquinas if m['activo']]

    def delete_maquina(self, maquina_id):
        """Desactivar una máquina (simula UPDATE activo=FALSE)."""
        for m in self.maquinas:
            if m['id_maquina'] == maquina_id:
                m['activo'] = False
                return True
        return False

    def get_maquina_by_id(self, maquina_id):
        """Obtener una máquina específica por ID."""
        for m in self.maquinas:
            if m['id_maquina'] == maquina_id:
                return m
        return None
