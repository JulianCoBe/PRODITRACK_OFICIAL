# models/codigo_paro_model.py
class CodigoParoModel:
    def __init__(self):
        # Lista simulada de códigos de paro
        self.codigos_paro = []
        self.next_id = 1  # Simulación de AUTO_INCREMENT

    def add_codigo_paro(self, codigo, descripcion):
        """Agregar un nuevo código de paro."""
        if codigo and descripcion:
            codigo_paro = {
                'id_codigo': self.next_id,
                'codigo': codigo,
                'descripcion': descripcion,
                'activo': True
            }
            self.codigos_paro.append(codigo_paro)
            self.next_id += 1
            return True
        return False

    def get_all_codigos_paro(self):
        """Obtener todos los códigos activos."""
        return [c for c in self.codigos_paro if c['activo']]

    def delete_codigo_paro(self, codigo_id):
        """Desactivar un código por ID."""
        for c in self.codigos_paro:
            if c['id_codigo'] == codigo_id:
                c['activo'] = False
                return True
        return False

    def get_codigo_paro_by_id(self, codigo_id):
        """Obtener un código específico por ID."""
        for c in self.codigos_paro:
            if c['id_codigo'] == codigo_id:
                return c
        return None
