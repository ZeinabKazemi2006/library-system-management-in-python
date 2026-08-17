from enums import UserRole
from datetime import datetime

class Staff(User):
    
    # class variable
    counter = 100
    
    def __init__(self , fullname , nationalID , phoneNumber , username , password , role ):
        super().__init__(fullname , nationalID , phoneNumber , username , password , role)
        self._employeeID = f"{counter}-emp"
        counter += 1
        
       
    @property 
    def employeeID(self):
        return self._employeeID 
    
      