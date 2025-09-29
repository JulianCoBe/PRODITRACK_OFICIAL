# models/aislador_model.py
class AisladorModel:
    def __init__(self):
        self.aisladores = []
        self.next_id = 1

    def add_aislador(self, codigo, descripcion):
        """Agregar un aislador (simula INSERT)."""
        if codigo and descripcion:
            aislador = {
                'id_aislador': self.next_id,
                'codigo': codigo,
                'descripcion': descripcion,
                'activo': True
            }
            self.aisladores.append(aislador)
            self.next_id += 1
            return True
        return False

    def get_all_aisladores(self):
        """Obtener aisladores activos."""
        return [a for a in self.aisladores if a['activo']]

    def delete_aislador(self, aislador_id):
        """Desactivar aislador."""
        for a in self.aisladores:
            if a['id_aislador'] == aislador_id:
                a['activo'] = False
                return True
        return False

    def get_aislador_by_id(self, aislador_id):
        for a in self.aisladores:
            if a['id_aislador'] == aislador_id:
                return a
        return None
