# models/user_model.py
class UserModel:
    def __init__(self):
        self.users = []
        self.next_id = 1

    def add_user(self, name, id_operario, rol, contraseña, imagen):
        """Agregar un usuario (simula INSERT en DB)."""
        if name and id_operario and rol and contraseña:
            user = {
                'id_usuario': self.next_id,
                'name': name,
                'id_operario': id_operario,
                'rol': rol,
                'contraseña': contraseña,
                'imagen': imagen,
                'activo': True
            }
            self.users.append(user)
            self.next_id += 1
            return True
        return False

    def get_all_users(self):
        return [u for u in self.users if u['activo']]

    def delete_user(self, user_id):
        for u in self.users:
            if u['id_usuario'] == user_id:
                u['activo'] = False
                return True
        return False

    def get_user_by_id(self, user_id):
        for u in self.users:
            if u['id_usuario'] == user_id:
                return u
        return None
