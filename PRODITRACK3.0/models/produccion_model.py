# models/produccion_model.py
# Modelo para manejar datos de Producción (simulado)

class ProduccionModel:
    def __init__(self):
        self.producciones = []
        self.next_id = 1  # Simula el AUTO_INCREMENT de la DB

    def add_produccion(self, fecha, turno, maquina, cantidad_buenas, cantidad_malas):
        """Agrega un nuevo registro de producción"""
        produccion = {
            'id_produccion': self.next_id,
            'fecha': fecha,
            'turno': turno,
            'maquina': maquina,
            'cantidad_buenas': cantidad_buenas,
            'cantidad_malas': cantidad_malas,
            'activo': True
        }
        self.producciones.append(produccion)
        self.next_id += 1
        return True

    def get_all_producciones(self):
        """Retorna solo los registros activos"""
        return [p for p in self.producciones if p['activo']]

    def delete_produccion(self, produccion_id):
        """Desactiva un registro en lugar de borrarlo"""
        for p in self.producciones:
            if p['id_produccion'] == produccion_id:
                p['activo'] = False
                return True
        return False

    def get_produccion_by_id(self, produccion_id):
        for p in self.producciones:
            if p['id_produccion'] == produccion_id:
                return p
        return None
