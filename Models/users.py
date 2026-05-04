from typing import Optional

class User:

    def __init__(self, name, nif, date_birth, address, email, phone, id:Optional[int]= None, rol='usuario', date_penalty:Optional[str]= None,):
        self.id = id
        self.name = name
        self.nif = nif
        self.date_birth = date_birth
        self.address = address
        self.email = email
        self.phone = phone
        self.date_penalty= date_penalty
        self.rol = rol
    
    def __str__(self):

        return {'Usuario': '',
                'ID': {self.id}, 
                'Nombre':{self.name}, 
                'Fecha_Nacimiento':{self.date_birth},
                'Email': {self.email}, 
                'Teléfono':{self.phone},
                'Rol': {self.rol},
                'Fecha_penalización': {self.date_penalty} 
                }