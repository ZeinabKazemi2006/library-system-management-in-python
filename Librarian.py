from enums import UserRole
from sttaf import Staff
class Librarian(Staff):
    
    def __init__(self , fullname , nationalID , phoneNumber , username , password , hiredDate ):
        super().__init__( fullname , nationalID , phoneNumber , username , password  , UserRole.LIBRARIAN )
        self._hiredDate = hiredDate
        
    @property
    def hiredDate():
        return self._hiredDate    