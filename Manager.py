from enums import UserRole
from sttaf import Staff

class Manager(Staff):
    
    def __init__(self , fullname , nationalID , phoneNumber , username , password):
        super().__init__(fullname , nationalID , phoneNumber , username , password , UserRole.MANAGER)