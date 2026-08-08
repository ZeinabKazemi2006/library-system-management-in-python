from enums import UserRole
from datetime import datetime

class Staff(User):
   
   
    def __init__(self , fullname , nationalID , phoneNumber , username , password , hiredDate  ):
        super().__init__(fullname , nationalID , phoneNumber , username , password , UserRole.LIBRARIAN)
        self._hiredDate = hiredDate
        
       
    @property 
    def hiredDate(self):
        return self._hiredDate 
    
      