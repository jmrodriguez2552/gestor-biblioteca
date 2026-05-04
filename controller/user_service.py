from Models.users import User

MAX_LOANS = 3

class UserService:
    def __init__(self, db):
        self.db = db
    

    def can_user_loan(self, user:User):

        if user.id is None:
            raise Exception('No se puede comprobar préstamos activos sin id de usuario')

        active_loans = self.db.get_count_active_loans(user.id)

        if active_loans >= MAX_LOANS:
            raise Exception(f'El usuario: {user.name} ha alcanzado el límite de préstamos')
        
        return True
    
    def add_user(self, user:User):

        found = self.db.get_user_by_nif(user.nif)
        if found is not None:
            raise Exception(f'El usuario con NIF: {user.nif} ya existe')
        
        user_id = self.db.insert_user(user.nif, user.name, user.date_birth, user.address, user.email, user.phone, user.rol)

        if user_id is None:
            raise Exception('Error al insertar al usuario en la base de datos')
        
        return True, 'Usuario añadido correctamente'
        
    
    def search_user_and_rol(self, nif, rol):
        
        user = self.db.get_user_by_nif(nif)

        if user is None:
            raise Exception(f'No existe usuario registrado con el NIF {nif}')
        
        if user.rol == rol:
            return True, 'Usuario y rol correctos'
        
        return False, 'Error: usuario y rol no se corresponden'
    
    def exit_user_app(self):
        self.db.close_db()
    

